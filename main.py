"""Write one line: the funniest excuse for wearing pajamas all day."""

import os
from pathlib import Path

LINE = (
    "My jeans saw what I did to the buffet yesterday and refused to come "
    "to work, so my pajamas \u2014 the only pants still speaking to me "
    "\u2014 covered the whole shift."
)



def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
