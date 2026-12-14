# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tryaomembe-source/product-photo-akun2/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tryaomembe-source/product-photo-akun2/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable prompt formula that turns any small product into a studio-grade
e-commerce photo. Every photographic decision is locked into a named slot
with a concrete default — surface, lighting, background, camera angle, lens,
and style — so the seller never has to guess. To reuse it, swap only the
`PRODUCT` slot plus one detail and keep the rest unchanged. A filled example
(a matte sage ceramic mug) shows exactly how the slots resolve into a
shootable scene.

## Run

```bash
python3 main.py
```

Writes the entry text to `entry.txt` inside the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable (default `/output`), creating the
directory if needed, and prints the text with its character and word counts.
The entry stays under 120 words and within the 780-character limit.

## License

MIT — see [LICENSE](LICENSE).
