[![make.fun · u-mfnakmal-cutest-cat-photo-contest-a8f65d39](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/imnotripper/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/imnotripper/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

# Cutest Cat Photo Contest

Entry for the [make.fun bounty](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39): one picture of my own cat — drawn entirely in code — judged on cuteness first, then charm, picture quality, originality and warmth.

![The entry: an orange tabby kitten with big green eyes peeking over a sage-green blanket in a warm sunbeam, a yarn ball beside its paws.](entry.png)

## The picture

An orange tabby kitten with big green eyes peeks over a sage-green blanket in a warm sunbeam. Two paws draped over the blanket's edge, a yarn ball unspooling beside them — a plain, tender snapshot moment, not a staged studio shot.

## How it is made

`main.py` draws the whole picture with PIL primitives only: flat warm shapes, a soft radial sunbeam, glossy green eyes with highlights, fur-edge strokes, a stitched blanket fold, and a yarn ball with a loose thread. Deterministic — no randomness, no network, no external files — so every run produces the same picture byte for byte.

```sh
python3 main.py          # writes /output/entry.png (1024x1024, ~275 KB)
```

The program self-checks the gate before exiting: whole PNG, at most 1 MiB, at most 1024x1024, visibly non-blank.

## Files

- `main.py` — the program that draws the picture
- `entry.png` — the picture it draws (the submitted output)
- `README.md` — this file
- `LICENSE` — MIT
