#!/usr/bin/env python3
"""Unpack an Operation Postern single-file package into files.

Package format (one block per file):

    === FILE: OperationPostern/descriptor.mod ===
    <file content>
    === END FILE ===

    === FILE: OperationPostern/gfx/flags/GER.tga (BINARY BASE64) ===
    <base64 lines>
    === END FILE ===

Old packs without the (BINARY BASE64) marker still unpack as text.
Paths are validated so a package cannot write outside --dest.
Exit code 0 = every block unpacked; 2 = malformed package / unsafe path.

Usage:
    python tools/unpack.py pack/OperationPostern.pack.txt [--dest .] [--check]
"""

import argparse
import base64
import binascii
import re
import sys
from pathlib import Path

FILE_RE = re.compile(r"^=== FILE: (.+?) ===\s*$")
END_RE = re.compile(r"^=== END FILE ===\s*$")
BINARY_MARKER = " (BINARY BASE64)"


def parse_pack(text):
    files = []  # (rel, body_text, is_binary)
    current = None
    is_binary = False
    buf = []
    for lineno, line in enumerate(text.splitlines(), 1):
        m = FILE_RE.match(line)
        if m:
            if current is not None:
                raise ValueError(f"line {lineno}: new FILE block before END FILE of '{current}'")
            current = m.group(1).strip()
            is_binary = current.endswith(BINARY_MARKER)
            if is_binary:
                current = current[: -len(BINARY_MARKER)].strip()
            buf = []
            continue
        if END_RE.match(line):
            if current is None:
                raise ValueError(f"line {lineno}: END FILE without a FILE block")
            body = "\n".join(buf) + ("\n" if buf and not is_binary else "")
            files.append((current, body, is_binary))
            current = None
            buf = []
            continue
        if current is not None:
            buf.append(line)
    if current is not None:
        raise ValueError(f"unterminated FILE block: '{current}' (missing === END FILE ===)")
    return files


def main(argv=None):
    ap = argparse.ArgumentParser(description="Unpack an Operation Postern .pack.txt package")
    ap.add_argument("pack", help="Path to the pack text file")
    ap.add_argument("--dest", default=".", help="Destination root (default: current directory)")
    ap.add_argument("--check", action="store_true", help="Only parse and list files; write nothing")
    args = ap.parse_args(argv)

    pack_path = Path(args.pack)
    if not pack_path.is_file():
        print(f"ERROR: pack file not found: {pack_path}", file=sys.stderr)
        return 2
    try:
        files = parse_pack(pack_path.read_text(encoding="utf-8-sig"))
    except ValueError as exc:
        print(f"ERROR: malformed pack: {exc}", file=sys.stderr)
        return 2
    if not files:
        print("ERROR: pack contains no FILE blocks", file=sys.stderr)
        return 2

    dest_root = Path(args.dest).resolve()
    seen = set()
    decoded = {}
    for rel, body, is_binary in files:
        if rel in seen:
            print(f"ERROR: duplicate FILE block for '{rel}'", file=sys.stderr)
            return 2
        seen.add(rel)
        target = (dest_root / rel).resolve()
        if dest_root not in target.parents and target != dest_root:
            print(f"ERROR: unsafe path in pack (escapes --dest): '{rel}'", file=sys.stderr)
            return 2
        if is_binary:
            try:
                decoded[rel] = base64.b64decode("".join(body.split()), validate=True)
            except (binascii.Error, ValueError) as exc:
                print(f"ERROR: invalid BASE64 in block '{rel}': {exc}", file=sys.stderr)
                return 2

    for rel, body, is_binary in files:
        size = len(decoded[rel]) if is_binary else len(body.encode("utf-8"))
        print(f"{'WOULD WRITE' if args.check else 'WRITE'} {rel} ({size} bytes{' base64' if is_binary else ''})")
        if not args.check:
            target = dest_root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if is_binary:
                target.write_bytes(decoded[rel])
            else:
                raw = body.encode("utf-8")
                if target.suffix == ".yml" and not raw.startswith(b"\xef\xbb\xbf"):
                    raw = b"\xef\xbb\xbf" + raw  # HOI4 localisation requires UTF-8 BOM
                target.write_bytes(raw)
    print(f"OK: {len(files)} file(s) {'checked' if args.check else 'unpacked'} into {dest_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
