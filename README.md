# Out-of-Office One-Liner

[![make.fun bounty](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/Mitselwixel/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/Mitselwixel/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard)

A tiny program for the make.fun "Out-of-Office One-Liner Showdown" bounty.
It writes a single short auto-reply line to `entry.txt` — warm enough to
send to a colleague, clear about when a reply will come, and with a gentle
path for anything that truly cannot wait.

## Run

```bash
python3 main.py
```

By default the line is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it somewhere else instead:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python standard library only; no dependencies.
