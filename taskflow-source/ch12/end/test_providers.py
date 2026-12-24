"""Check both offline protocols at the conversation boundary.
Book: Chapter 12, section 12.1
Run: python test_providers.py
"""
import unittest
from edualc.loop import run
from edualc.providers import PROFILES, adapter, fixture
from edualc.protocols import decode_other, encode_other


class ProtocolTests(unittest.TestCase):
    def test_two_rounds(self):
        for profile, (_, key, _, _) in PROFILES.items():
            sent = []

            def capture(host, credential, body):
                sent.append(body)
                return fixture(profile)(host, credential, body)

            reply = adapter(profile, "sample", {key: "fake"}, capture)
            result = run("Read.", reply, event=lambda r: None)
            self.assertEqual(result, ("answer", "Receipt received.", 1))
            self.assertEqual(len(sent), 2)
            last = sent[-1]["messages"][-1]
            if profile == "other":
                self.assertEqual(last["content"][0]["tool_use_id"], "sample-1")
            else:
                self.assertEqual(last["tool_call_id"],
                                 sent[-1]["messages"][-2]["tool_calls"][0]["id"])

    def test_missing_id(self):
        sample = dict(stop_reason="tool_use", content=[
            dict(type="tool_use", name="read_line", input={"key": "line"})])
        result = run("Read.", lambda m, t: decode_other(sample))
        self.assertEqual((result[0], result[2]), ("invalid-call", 0))

    def test_text_only(self):
        reply = adapter("other", "text", {}, None, supports_tools=False)
        self.assertEqual(run("Read.", reply)[::2], ("unverified", 0))

    def test_bad_arguments(self):
        message = dict(role="assistant", tool_calls=[
            dict(id="a", function=dict(name="read_line", arguments="{"))])
        with self.assertRaises(ValueError):
            encode_other("sample", [message], [])


if __name__ == "__main__":
    unittest.main()
