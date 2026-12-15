import os
from pathlib import Path


ENTRY = (
    "Shoot [product] on [surface] against [background]. Use [lighting] from "
    "[light direction]. Frame from [angle] with an 85 mm-equivalent lens look. "
    "Keep the whole item sharp with crop room and a soft contact shadow. Match "
    "its shape, color, finish, and markings. Avoid props, blown highlights, "
    "warped edges, added text, and watermarks.\n\n"
    "Example: Shoot a cobalt ceramic espresso cup on matte ivory acrylic "
    "against a warm white sweep. Use a large diffused softbox from upper left. "
    "Frame slightly above at three-quarter view with an 85 mm-equivalent lens "
    "look. Keep the cup and handle sharp with crop room and a soft contact "
    "shadow. Preserve the round rim and cobalt glaze. Avoid props, blown "
    "highlights, warped edges, added text, and watermarks.\n"
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
