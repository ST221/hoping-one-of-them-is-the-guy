# Level 99 at Fishing

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/ST221/hoping-one-of-them-is-the-guy/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/ST221/hoping-one-of-them-is-the-guy/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A hero reviews the player who left the princess waiting while they went fishing:

> Two stars. The princess has been locked in the tower for 60 hours while you make me fish. I'm level 99 at fishing now. I don't know how to tell her.

## Run

```
MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

`main.py` checks that the review is one non-empty line of at most 199 characters and opens with its rating, then writes it to `entry.txt`. It uses only the standard library.
