# Tiny LIS golf entry

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/caozhi921-afk/makefun-tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/caozhi921-afk/makefun-tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Shortest-Python entry for make.fun's "Tiny LIS: Shortest Python Subsequence
Solver Wins" bounty. `main.py` (Python 3.13, standard library only) reads
`/input/<id>.in` files and writes, for each test case, the length of the
longest strictly increasing subsequence to `/output/<id>.out`, using the
patience-sorting tails array with `bisect_left`.

Example: input cases `10 9 2 5 3 7`, `7 7 7 7 7` and `0 1 0 3 2 3 8 4`
produce output lines `3`, `1` and `5`.
