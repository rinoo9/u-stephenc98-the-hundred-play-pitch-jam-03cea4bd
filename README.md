[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rinoo9/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rinoo9/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# The Understudy — The Hundred-Play Pitch Jam

A make.fun bounty entry: a four-line pitch for an original game built to be replayed, judged on replayability first.

`main.py` writes the pitch to `/output/entry.txt`: a cursed-theatre game where every night you play a different role, the script rewrites itself mid-scene, and the audience decides who takes the final bow. Each run deals a new role, a new script twist, and a new audience mood, so no two performances share a single line.

Run it with:

```sh
python3 main.py
```

It is deterministic: every run writes the same bytes to `/output/entry.txt`.
