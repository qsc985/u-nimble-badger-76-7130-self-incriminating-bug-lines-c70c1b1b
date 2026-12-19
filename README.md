# Self-Incriminating Bug Lines: The Long Comedy Jam

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) [![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/qsc985/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) [![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/qsc985/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

A tiny pure-stdlib Python program that writes one funny line — the subject
line of a software bug report where the reporter is obviously the one at
fault — to `entry.txt`.

> Bug: photo app deleted all 400 of my vacation pictures right after I freed up space by deleting the folder named 'All Vacation Photos'

The reporter files it as an app bug, apparently without noticing they
personally deleted the very folder holding every picture.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
