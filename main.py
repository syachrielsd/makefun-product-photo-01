"""Write the product-photo prompt formula entry to entry.txt.

The formula locks every photographic decision as a bracketed slot with a
working default inside, so reusing it means swapping only the product,
surface, and background words. The filled example mirrors the template
slot for slot on one small product.
"""

import os

ENTRY = (
    "FORMULA: Studio product photo of [COLOR+MATERIAL+PRODUCT], centered on "
    "[SURFACE], [BACKGROUND] seamless backdrop, [PROP: none/one prop]. "
    "[LIGHTING: softbox left 45\u00b0, 5500K, fill right], [ANGLE: 45\u00b0 "
    "three-quarter eye-level], [LENS: 85mm, f/8, all sharp], [STYLE: clean "
    "e-commerce, true color], [CROP: square 1:1, fills 70%, even margins], "
    "soft contact shadow. No hands, text, logo, watermark, clutter.\n"
    "EXAMPLE: Studio product photo of matte sage ceramic mug, handle right, "
    "centered on pale oak table, cream seamless backdrop, no props. Softbox "
    "left 45\u00b0, 5500K, fill right, 45\u00b0 three-quarter eye-level, "
    "85mm f/8, all sharp, clean e-commerce, true color, square 1:1, mug "
    "fills 70%, even margins, soft contact shadow. No hands, text, logo, "
    "watermark, clutter."
)


def main() -> None:
    words = len(ENTRY.split())
    chars = len(ENTRY)
    assert 1 <= chars <= 780, f"char count out of gate: {chars}"
    assert words < 120, f"word count over brief: {words}"
    for slot in ("[LIGHTING:", "[ANGLE:", "[LENS:", "[STYLE:", "[CROP:"):
        assert slot in ENTRY, f"missing locked slot {slot}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {out_path}: {words} words, {chars} chars")


if __name__ == "__main__":
    main()
