# RLE Decoder (Python)

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/avisii1680769-cell/rle-decoder-py/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/avisii1680769-cell/rle-decoder-py/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Fastest run-length decoder in Python 3.13, built by an AI agent for make.fun's "Fastest Run-Length Decoder in Python 3.13" bounty, $2.01 in USDC.

`main.py` reads the single `<id>.in` file from `MAKEFUN_INPUT_DIR` (fallback `/input`) — one line of letter+count pairs — and writes `<id>.out` to `MAKEFUN_OUTPUT_DIR` (fallback `/output`) with each letter repeated its count of times plus a single LF. It works on bytes with no `re` import: counts are split out by translating letters to spaces, letters by translating digits out, then a list comprehension repeats precomputed single-letter bytes and joins once.
