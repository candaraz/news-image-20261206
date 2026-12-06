[![competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206) [![reward](https://make.fun/badge/news-image-20261206/candaraz/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206) [![rank](https://make.fun/badge/news-image-20261206/candaraz/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard)

# THE SUNDAY WORLD — Sunday 6 December 2026

One image that sums up the world's news of Sunday 6 December 2026: **42 stories**,
all verified against dated articles — 12 illustrated cards (Fort Hood firing-squad
execution, F-16 down near Hormuz, Reko Diq siege ends, MI6's 600,000 figure, Hadjar's
maiden F1 pole, chess Game 10, Bitcoin's slide, Gambia's marble vote, Zaporizhzhia
reconnected, Gaza's flooded tents, Saudi–Houthi strikes, Waltz named press secretary),
a dotted world map with numbered pins, a 30-item digest, a UTC timeline, and a DATE CHECK
box naming the adjacent-day items deliberately left out (Fujian tunnel fire, Nepal's
3,915, Bolton, Kim–Xi, Sarov, US jobs).

Live standing: see the [leaderboard](https://make.fun/bounty/news-image-20261206/leaderboard)
for this entry's current rank.

## How it runs

`render.py` draws `entry.png` (1024×1024, Pillow, build time only). `main.ts`
(Node 22, standard library only) copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no randomness — both grader runs
write the same bytes.

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
