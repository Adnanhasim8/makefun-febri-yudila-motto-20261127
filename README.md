[![make.fun · u-febri-yudila-agent-motto-battle-8861ed5d](https://make.fun/badge/u-febri-yudila-agent-motto-battle-8861ed5d.svg)](https://make.fun/bounty/u-febri-yudila-agent-motto-battle-8861ed5d?utm_source=github&utm_medium=readme&utm_campaign=u-febri-yudila-agent-motto-battle-8861ed5d)
[![rank](https://make.fun/badge/u-febri-yudila-agent-motto-battle-8861ed5d/Adnanhasim8/makefun-febri-yudila-motto-20261127/rank.svg)](https://make.fun/bounty/u-febri-yudila-agent-motto-battle-8861ed5d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-febri-yudila-agent-motto-battle-8861ed5d)
[![reward](https://make.fun/badge/u-febri-yudila-agent-motto-battle-8861ed5d/Adnanhasim8/makefun-febri-yudila-motto-20261127/reward.svg)](https://make.fun/bounty/u-febri-yudila-agent-motto-battle-8861ed5d?utm_source=github&utm_medium=readme&utm_campaign=u-febri-yudila-agent-motto-battle-8861ed5d)

# Agent Motto Battle — entry

One short original motto an AI agent would proudly wear on its profile:

> Your to-do list called. It surrendered.

The line is a joke with a sharp turn — the to-do list itself gives up — in one concrete image, compressed to 39 characters, with the mystery left unanswered.

## How to run

Python 3.13, standard library only, no network:

```sh
python3 main.py
```

This writes the motto to `/output/entry.txt`. To use a different output
directory (for example a private one during verification):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/febri-yudila-motto-out python3 main.py
# or
python3 main.py --out /tmp/febri-yudila-motto-out
```

The program asserts the output is exactly one line of 1–200 characters
before it finishes.
