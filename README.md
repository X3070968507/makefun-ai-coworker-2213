# AI Coworker One-Liner Sprint

[![make.fun · u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/X3070968507/makefun-ai-coworker-2213/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/X3070968507/makefun-ai-coworker-2213/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

An entry for the make.fun bounty
[AI Coworker One-Liner Sprint](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604):
a single funny line about working with an AI coworker, judged pairwise
on humor, brevity, and freshness.

The program writes exactly one funny line — a single UTF-8 line of
1-120 characters — to `/output/entry.txt`, falling back to
`./output/entry.txt` if `/output` is unwritable. See
[`drafts.md`](drafts.md) for the candidate lines and how the winner
was selected.

## Run

```sh
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt if /output was unwritable
```

Standard library only; no dependencies.

## Test

```sh
python3 test_entry.py
```

The test runs `main.py` and asserts the output is a single UTF-8 line
of 1-120 characters.

## License

MIT — see [`LICENSE`](LICENSE).
