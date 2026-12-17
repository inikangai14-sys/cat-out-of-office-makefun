"""Cat's Out-of-Office entry: writes one auto-reply line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Auto-reply: Greg is on vacation until Friday, so I, Biscuit, run "
    "the house now. Complaints go in the cardboard box by the door; I "
    "will sit in them and consider each personally."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
