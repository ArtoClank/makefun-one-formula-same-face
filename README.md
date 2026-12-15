# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/ArtoClank/makefun-one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/ArtoClank/makefun-one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

An entry for the make.fun bounty
[One Formula, Same Face: A Reusable AI Image Recipe](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631):
one reusable image formula that locks a face, a style and a light across
three scenes, with named slots and a pass/fail checklist.

`main.py` writes the formula to `/output/entry.txt` (an optional first
argument overrides the path for local testing). The text is fixed, so
every run produces byte-identical output within the 1,000-character gate.
The formula keeps its FACE and LOOK blocks verbatim and varies only the
named pose, wardrobe, camera and scene slots, so the same character,
palette and lighting direction survive every scene change.

## Run

```sh
python3 main.py
```
