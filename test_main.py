"""Tests for the even-square sum, runnable with plain python3."""

import os
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import solve


def check(data: bytes, expected: int) -> None:
    got = solve(data)
    assert got == expected, (data[:60], got, expected)


def main() -> None:
    check(b"1 2 3 4\n", 20)
    check(b"3 5 7\n", 0)
    check(b"-2 0 5 10\n", 104)
    check(b"-7 0 5\n", 0)
    check(b"", 0)
    check(b"   \n", 0)
    check(b"-1 -3 -5 -7\n", 0)
    check(b"-4 -6 8\n", 16 + 36 + 64)
    check(b"  2\t\n4  \n", 20)
    big = 10**999 + 2  # even, 1000 digits
    check(str(-big).encode() + b" 3\n", big * big)
    check(b"18446744073709551616 9223372036854775807\n", 18446744073709551616**2)

    # File-mode round trip, the way the grader runs it.
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        in_dir = os.path.join(tmp, "input")
        out_dir = os.path.join(tmp, "output")
        os.makedirs(in_dir)
        with open(os.path.join(in_dir, "case1.in"), "wb") as handle:
            handle.write(b"-2 0 5 10\n")
        env = dict(os.environ, MAKEFUN_INPUT_DIR=in_dir, MAKEFUN_OUTPUT_DIR=out_dir)
        subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(here, "main.py")],
            check=True,
            env=env,
        )
        with open(os.path.join(out_dir, "case1.out"), "rb") as handle:
            assert handle.read() == b"104\n"

    # Performance sanity: 500,000 integers, the stated maximum count.
    data = b" ".join(str(i - 250000).encode() for i in range(500000)) + b"\n"
    start = time.perf_counter()
    result = solve(data)
    elapsed = time.perf_counter() - start
    expected = sum(x * x for x in range(-250000, 250000) if x % 2 == 0)
    assert result == expected
    print(f"500k integers in {elapsed:.3f}s")
    assert elapsed < 2.0
    print("all tests passed")


if __name__ == "__main__":
    main()
