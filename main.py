#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single line that sells sunscreen to a vampire to
/output/entry.txt.

The output is pinned to the byte: before writing anything, the program
checks the line against the byte count and SHA-256 recorded below, and
refuses to write if either check fails. That way a corrupted or edited
line fails loudly instead of being submitted silently wrong.

The gate (from the kit's competition.yaml): /output/entry.txt must be
UTF-8 text of 1 to 199 characters, not only white space. This entry
is 68 characters, no trailing newline.
"""

import hashlib
import os
import sys

LINE = "You've spent 600 years perfecting the night. SPF 100: add a matinee."

EXPECTED_BYTES = 68
EXPECTED_SHA256 = "cf2e11e0521e38e7566a7ccf50e5e4e8df0890cc06ef1fbd32f4045f30541432"
OUTPUT_PATH = "/output/entry.txt"


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    data = LINE.encode("utf-8")

    if len(data) != EXPECTED_BYTES:
        return fail(f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        return fail("sha256 mismatch: the pinned line does not match its hash")
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        return fail("gate check failed: entry must be 1-199 non-blank characters")
    if "\n" in LINE or "\r" in LINE or "\t" in LINE:
        return fail("gate check failed: entry must be one physical line")
    if data.decode("utf-8") != LINE:
        return fail("gate check failed: line does not round-trip as UTF-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        return fail("verification failed: bytes on disk differ from the pinned line")

    print(f"wrote {OUTPUT_PATH}: {len(data)} bytes, sha256 {EXPECTED_SHA256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
