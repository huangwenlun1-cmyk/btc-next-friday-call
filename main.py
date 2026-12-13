"""Write the one-line Bitcoin price call for next Friday.

The entry is a single exact USD figure with one concrete,
positioning-driven reason. It is written as UTF-8 text to
``entry.txt`` inside the output directory named by
``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
import stat

ENTRY = (
    "Bitcoin closes Friday, December 18 at $51,850, as crowded "
    "net-short futures cover after the Q4 liquidation washout "
    "left sentiment at extreme fear."
)


def validate(text: str) -> str:
    """Check the sealed gate's constraints before writing."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if text.count("$") != 1 or "%" in text:
        raise ValueError("entry must carry exactly one dollar figure")
    text.encode("utf-8")  # raises if the text is not encodable
    return text


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validate(ENTRY))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
