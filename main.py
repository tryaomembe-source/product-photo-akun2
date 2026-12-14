#!/usr/bin/env python3
"""Product Photo Prompt Formula — Akun 2 entry generator.

Writes one reusable studio product-photo prompt formula (fill-in
template plus a filled example) to entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Studio product photo of [PRODUCT: ___] on [SURFACE: matte white acrylic], "
    "[LIGHTING: large softbox upper-left, gentle fill right, soft shadow], "
    "[BACKGROUND: seamless warm-white, copy space for cropping], "
    "[ANGLE: 45-degree three-quarter, level with product, centered], "
    "[LENS: 85mm, f/8, sharp readable label, true color], "
    "[STYLE: clean e-commerce hero, no hands, no random props]. "
    "Swap only PRODUCT + one detail; keep the rest. "
    "Example: studio product photo of a matte sage ceramic mug with speckled "
    "glaze, handle right, centered on matte white acrylic, softbox upper-left, "
    "gentle fill right, soft shadow beneath, seamless warm-white background, "
    "copy space above, 45-degree three-quarter "
    "angle, 85mm f/8, sharp glaze detail, clean e-commerce hero, no hands."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
