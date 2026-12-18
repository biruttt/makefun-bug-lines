import os
from pathlib import Path

ENTRY = "Bug: app deleted production after I confidently clicked 'yes, I'm sure' three times."


def main() -> None:
    """Print the entry and, when requested, save it without a trailing newline."""
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        output_path = Path(output_dir) / "entry.txt"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
