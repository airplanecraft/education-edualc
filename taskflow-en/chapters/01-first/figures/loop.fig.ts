import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string, string>) {
  const box = (x: number, y: number, width: number, title: string, body: string) => {
    s.panel(x, y, width, 73);
    s.label(x + 12, y + 27, title, { anchor: 'start', mono: true, size: 17, color: '#213854' });
    s.label(x + 12, y + 55, body, { anchor: 'start', size: 16, color: '#16756b' });
  };
  box(8, 10, 206, t.input, t.question);
  box(316, 10, 232, t.tools, t.available);
  box(146, 127, 264, t.model, t.request);
  box(8, 252, 206, t.permission, t.decision);
  box(316, 252, 232, t.local, t.read);
  s.arrow(110, 83, 174, 123);
  s.arrow(428, 83, 380, 123);
  s.arrow(183, 202, 110, 248);
  s.label(84, 223, t.readRequest, { size: 15 });
  s.arrow(214, 278, 310, 278);
  s.label(265, 266, t.allow, { size: 15 });
  s.arrow(437, 249, 389, 205);
  s.label(449, 214, t.result, { size: 15 });
  s.arrow(77, 325, 77, 357);
  s.label(107, 382, t.deny, { size: 16 });
  s.arrow(275, 202, 275, 217);
  s.label(275, 234, t.stop, { size: 15 });
  return { width: 560, height: 398 };
}
