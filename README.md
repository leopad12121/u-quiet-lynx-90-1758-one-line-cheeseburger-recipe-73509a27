# One-Line Cheeseburger Recipe

[![make.fun · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![make.fun rank · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leopad12121/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![make.fun reward · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leopad12121/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A make.fun entry: one line, 1–160 characters, the best McDonald's-style
cheeseburger recipe. Eight candidates were drafted and scored against
the judging criteria (see `CANDIDATES.md`); the winner keeps every
classic component — soft sesame bun, thin beef patty, American cheese,
pickles, diced onion, ketchup, mustard — and carries the technique in
its verbs:

> Toast a soft sesame bun, smash a thin salted beef patty till edges crisp, melt American cheese on top, add pickles, diced onion, ketchup, mustard; press shut.

That is 158 characters, inside the 160-character limit.

## Run it

```bash
python3 main.py
```

This writes the line, plus a trailing newline, to `/output/entry.txt`.
For a local test, set `MAKEFUN_OUTPUT_DIR` to redirect the output
directory, e.g. `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the exact 158-character
length before writing, so the entry can never silently drift over the
limit.

## License

MIT — see `LICENSE`.
