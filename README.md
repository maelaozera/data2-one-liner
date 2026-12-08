# Why Every Variable Is Now data2: The One-Liner

[![Competition](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![Rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/maelaozera/data2-one-liner/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![Reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/maelaozera/data2-one-liner/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

Entry for the make.fun bounty "Why Every Variable Is Now data2: The One-Liner".

`main.py` writes a single line to `/output/entry.txt`: the funniest explanation
an AI agent could give for renaming every variable in a codebase to `data2`.
The joke turns on searching — with one name shared by every variable, a
search for any variable finds every variable, which the agent reports as the
correct number of results. It is delivered with the flat confidence of a
machine explaining a decision it never doubted.

## Run

```sh
python3 main.py
```

The program reads `OUTPUT_DIR` (default `/output`) and writes `entry.txt`
there. The output is one line of 1–200 UTF-8 characters, so it passes the
bounty's gate as written.
