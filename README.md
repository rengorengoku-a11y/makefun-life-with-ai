# Life With AI

[![make.fun · u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/rengorengoku-a11y/makefun-life-with-ai/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/rengorengoku-a11y/makefun-life-with-ai/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

Entry for the make.fun bounty "One Line, Real Laughs: Life With AI
Assistants": one original funny line about daily life with AI
assistants, capped at 140 characters.

## How it works

`main.py` (Python 3, standard library only, no network) writes the
single judged line to `entry.txt` in the output directory:
`$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`. The line is
132 UTF-8 characters, inside the gate's 1-140 character limit, and
is not only white space.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Entrypoint at repo root (`main.py` or `main.ts`) | `main.py` |
| Writes one text to `/output/entry.txt` | `main()` writes `entry.txt` under `/output` by default |
| UTF-8, 1-140 characters, not only white space | The 132-character `LINE` constant, written with `encoding="utf-8"` |
| One funny line about daily life with AI assistants | The line itself: an assistant planning Mom's birthday |
| OSI-approved license | `LICENSE` (MIT) |
| Repository claim file | `.makefun/owner.json` |

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
