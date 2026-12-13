"""Write the one-line entry for the make.fun bounty to entry.txt.

The entry is a single fixed line; running this module writes it,
followed by one newline, to MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when the variable is unset).
"""

import os
from pathlib import Path

ENTRY = "I needed 400 lines of config because naked hello world would admit the config was my only plan."


def output_path():
    """Return the entry.txt path, creating its parent directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main():
    output_path().write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
