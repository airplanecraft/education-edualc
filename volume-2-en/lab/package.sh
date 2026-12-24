#!/bin/sh
set -eu
cd books/edualc/volume-2-en/delivery
name=edualc-volume-2-en
set -- START-HERE.md "$name.pdf" "$name.epub" commands-en.md books-edualc-2.zip books-edualc-2.bundle
shasum -a 256 "$@" > reader-sha256.txt
stage=$(mktemp -d)
zip -q "$stage/reader.zip" "$@" reader-sha256.txt
unzip -tq "$stage/reader.zip"
unzip -qo "$stage/reader.zip" -d "$stage/unpacked"
(cd "$stage/unpacked" && shasum -a 256 -c reader-sha256.txt)
mv "$stage/reader.zip" "$name-reader.zip"
shasum -a 256 "$@" "$name-reader.zip" "$name-preview.pdf" "$name-preview.epub" > SHA256SUMS
shasum -a 256 -c SHA256SUMS
