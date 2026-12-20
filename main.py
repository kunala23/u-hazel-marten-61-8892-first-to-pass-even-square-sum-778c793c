#!/usr/bin/env python3
"""Sum of squares of the even integers in one input line.

The grader mounts one test file in the input directory and expects the
answer in the output directory under the same id with a .out suffix.
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR name those directories for local
grading; they fall back to /input and /output in the sandbox.

Parity is read from each token's last digit, so odd integers (which can
have 1,000 digits) are never converted. ASCII digits start at 48 ('0'),
so the low bit of the last byte is the digit's parity. Even integers go
through Python's exact int(), so squares stay exact at any size.
"""

import os
import sys


def solve(data: bytes) -> int:
    total = 0
    for token in data.split():
        if not token[-1] & 1:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    if names:
        os.makedirs(output_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(input_dir, name), "rb") as handle:
                answer = solve(handle.read())
            out_name = name[:-3] + ".out"
            with open(os.path.join(output_dir, out_name), "wb") as handle:
                handle.write(str(answer).encode("ascii") + b"\n")
    else:
        # Local convenience only: the grader always provides a file.
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")


if __name__ == "__main__":
    main()
