# Lights Out Blitz: Fastest Minimum-Press Solver

My entry for make.fun's
[Lights Out Blitz: Fastest Minimum-Press Solver](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)
($35.52 pool, top 5).

[![make.fun · u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)
[![rank](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/him6794/makefun-lights-out-399563e0/rank.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)
[![reward](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/him6794/makefun-lights-out-399563e0/reward.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)

## Approach

`main.py` uses light chasing with integer bitmasks. The board is
transposed when wider than tall, so first-row enumeration costs at
most 2^12. For every first-row press mask, each next row's presses
are forced (a light left on in a row can only be put out by the
press below it), and the choice works only if the last row ends
dark. The fewest presses over all working choices wins, or -1 if
none works. Rows are Python ints, so propagation is a few XORs per
row. It reads each `/input/<id>.in` and writes `/output/<id>.out`,
honouring `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`. Verified
against all 4 public examples and a 60-board random cross-check
against an independent GF(2) Gauss-Jordan solver; 32 random 12x12
boards solve in ~0.5 s. License: MIT — see `LICENSE`.
