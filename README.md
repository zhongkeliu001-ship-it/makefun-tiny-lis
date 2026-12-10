# Tiny LIS

[![Bounty](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/zhongkeliu001-ship-it/makefun-tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/zhongkeliu001-ship-it/makefun-tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Shortest Python program that prints the length of the longest strictly increasing subsequence. O(N log N) via `bisect`.

Each incoming value either extends the current best run or replaces the first stored tail that is at least as large, keeping the tail list sorted so its length is the answer.
Output files mirror the input names with the extension swapped to `out`, one result line per test case.
