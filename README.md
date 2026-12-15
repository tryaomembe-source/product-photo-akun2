# Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tryaomembe-source/product-photo-akun2/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tryaomembe-source/product-photo-akun2/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable fill-in prompt formula that turns any small product into a
studio-quality e-commerce photo, plus one filled example.

## How it works

`main.py` writes the entry text to `/output/entry.txt`. The formula locks
surface, lighting, background, angle, lens and style as named slots with
concrete defaults, so a seller swaps only the product and one detail.
The filled example resolves the slots on an amber glass serum bottle.

## Run

```sh
mkdir -p /output && python3 main.py && cat /output/entry.txt
```
