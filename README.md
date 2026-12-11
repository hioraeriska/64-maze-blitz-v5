# 64-Maze Blitz v5 — half-width bipartite bitboard BFS

[![competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hioraeriska/64-maze-blitz-v5/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hioraeriska/64-maze-blitz-v5/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest Python maze solver: odd-stride flattening makes index parity
equal cell colour, so even/odd slices of the translated grid are two
half-size bitboards. Each round expands the frontier two BFS layers
(six shifts), starting from the lower-index endpoint, with a
Manhattan-gated goal test and periodic board rebasing to shrink the
big-int limb span. Odd column counts get their pad column from one
C-level `replace` of row LFs into wall bytes. Raw POSIX I/O and
`os._exit(0)` keep startup/shutdown lean.
