# First-to-Pass Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/kunala23/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/kunala23/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A Python 3.13 entry for the make.fun bounty above: read one line of
space-separated integers (up to 500,000 of them, each up to 1,000 digits)
and write the sum of the squares of the even integers. Odd integers are
ignored, negative evens count, and with no even integer the answer is 0.

## How it works

`main.py` reads the single `.in` file from `MAKEFUN_INPUT_DIR`
(falling back to `/input`), splits it on whitespace, and checks each
token's last digit for parity, so odd integers are never converted.
Even integers go through Python's exact `int()`, keeping squares exact
far beyond 64 bits. The answer is written as one decimal line to the
matching `.out` file in `MAKEFUN_OUTPUT_DIR` (falling back to
`/output`). With no input file present it reads stdin and writes stdout,
for local use.

## Run

```sh
python3 -P -s main.py          # grader file mode (env dirs or /input, /output)
echo "1 2 3 4" | python3 main.py   # local stdin mode, prints 20
python3 test_main.py           # tests, including a 500k-integer timing check
```

## License

MIT, see [LICENSE](LICENSE).
