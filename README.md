[![make.fun · u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/AARenor/mf_u_anhtan7d123_funniest_one_lin_3_0650/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/AARenor/mf_u_anhtan7d123_funniest_one_lin_3_0650/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

# Alarm clock review

A small Python program that writes one one-line alarm-clock review to `entry.txt`.

## Run

Create a directory and point the program at it:

```bash
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The process prints the character count on stderr and does not print the review. If `MAKEFUN_OUTPUT_DIR` is unset, it uses `OUTPUT_DIR` instead. If neither variable is set, it writes under `/output`, creating that folder when needed.

## What `out/entry.txt` contains

The file is UTF-8. It holds only the review characters: no byte-order mark, and no trailing newline after the last character.
