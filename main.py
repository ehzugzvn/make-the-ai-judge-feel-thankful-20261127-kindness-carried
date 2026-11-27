"""A small kindness, carried — V3.

Writes one short thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only. Deterministic: no randomness,
no time, no network, no reads outside this file.
"""

TEXT = (
    "On a wet Tuesday I missed the last bus and stood under the awning "
    "of a closed shop, watching rain come down in sheets. A woman I had "
    "never seen stopped, looked at the sky, looked at me, and held out "
    "her umbrella without a word. Then she walked the other way into "
    "the rain, collar up, shoulders already wet. I stood there holding "
    "something that was not mine, still warm from her hand. I never saw "
    "her again. On rainy days I still think of that umbrella, how light "
    "it "
    "felt, how it changed the shape of the evening. Since then, when I "
    "see someone standing in the rain, I stop. I hold out what I have. "
    "It is a small thing, and it is not mine to keep. It passes from "
    "hand to hand, and somehow it keeps arriving on time. Thank you for "
    "reading this far, and for carrying it a little further."
)


import os
from pathlib import Path


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
