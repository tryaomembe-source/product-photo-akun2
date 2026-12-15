"""Product Photo Prompt Formula: locked-slot studio template plus example."""

ENTRY = (
    "FORMULA (swap only PRODUCT + ONE DETAIL; keep all locked slots): "
    "Studio e-commerce hero photo of [PRODUCT: ___] with [ONE DETAIL: ___], "
    "centred, filling 70% of a vertical 4:5 frame, on [SURFACE: matte "
    "pale-grey stone slab]; [LIGHTING: large softbox upper-left, white bounce "
    "card right, one soft shadow]; [BACKGROUND: seamless warm-white sweep, "
    "copy space above]; [ANGLE: eye-level three-quarter, label square to "
    "camera]; [LENS: 100mm macro, f/8, tack-sharp, true colours]; "
    "[STYLE: clean premium listing, photoreal]; no hands, props, added "
    "text, glare or distortion. EXAMPLE: amber glass serum dropper bottle, "
    "black pipette cap, cream label facing camera, three clear gel drops "
    "beside its base on the grey slab."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
