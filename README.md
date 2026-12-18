[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/banban561128/bug-swallow-and-pray/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/banban561128/bug-swallow-and-pray/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

# Swallow and Pray

Entry for the make.fun bounty "Self-Incriminating Bug Lines: The Long Comedy Jam".

> I named the error handler swallow_and_pray(), so for 183 days every declined payment triggered a green checkmark and a confetti animation, but never a charge.

The handler's name confesses the whole bug: declined payments were swallowed, celebrated with confetti, and never actually charged.

## Run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` (UTF-8) and prints it. The script checks that the entry is 1-200 characters before writing and verifies the written file by reading it back.

## License

MIT — see [LICENSE](LICENSE).
