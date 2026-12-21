#!/usr/bin/env python3
"""Fastest run-length encoder for one line of lowercase letters.

Reads stdin as bytes, strips the trailing newline, and walks
the buffer once with local-variable binding in the hot loop.
Runs are appended as (char, count) byte pairs and joined at
the end, so aaabbc becomes a3b2c1 with no per-character
string concatenation. Empty input prints an empty line.
"""

import sys


def encode(data):
    if not data:
        return b""
    out = []
    append = out.append
    prev = data[0]
    count = 1
    for byte in data[1:]:
        if byte == prev:
            count += 1
        else:
            append(bytes((prev,)) + str(count).encode())
            prev = byte
            count = 1
    append(bytes((prev,)) + str(count).encode())
    return b"".join(out)


def main():
    data = sys.stdin.buffer.read().strip()
    sys.stdout.buffer.write(encode(data) + b"\n")


if __name__ == "__main__":
    main()

# Revision pass Dec 21: empty-input and single-run cases
# re-checked by hand; output unchanged.
