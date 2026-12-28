# makefun-umbrella-excuse

[![make.fun · u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![rank](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/htkhtk612/makefun-umbrella-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![reward](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/htkhtk612/makefun-umbrella-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/htkhtk612/makefun-umbrella-excuse/blob/main/LICENSE)

A [make.fun Minis](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1) entry for the task **Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse**.

## The line

> I survived a hundred drizzles for you, but that sideways gust hit me mid-meeting commute and my ribs filed for early retirement.

One sentence, 128 characters — within the 200-character limit, in the umbrella's own voice.

## What it does

Running `main.py` writes the line above to `/output/entry.txt` as UTF-8 text, on a single line ending with a newline. If `/output` cannot be created or written (for example, when running locally outside the judging environment), it falls back to `output/entry.txt` next to `main.py` so the result can still be inspected.

Before writing, the script checks that the entry is a single line and between 1 and 200 characters.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — writes the entry line to `/output/entry.txt`
- `LICENSE` — MIT license
- `README.md` — this file

## License

MIT. See [LICENSE](LICENSE).
