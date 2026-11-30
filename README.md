# Funniest Robot Vacuum Dating Bio

[![make.fun · u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![rank](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/garyadrianto1/funniest-robot-vacuum-dating-bio/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![reward](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/garyadrianto1/funniest-robot-vacuum-dating-bio/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)


One-line entry for the make.fun bounty
[u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
— a dating bio written as if by a robot vacuum, judged by an AI judge
(GLM 5.3 Flash, pairwise).

> I may be bad with directions, but I always find my way back to you. And to my charger.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the line above to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` — or the current working
directory when that variable is unset or empty. The output is exactly
the line's bytes: no trailing newline, no extra whitespace, byte-identical
on every run.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
