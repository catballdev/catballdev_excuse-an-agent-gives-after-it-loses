#!/usr/bin/env python3
"""
Read line.txt and copy its contents to entry.txt in the output directory.

Uses pathlib to resolve the path relative to main.py's own location,
honours MAKEFUN_OUTPUT_DIR environment variable (default /output),
sets file mode 0644 on written files, and is fully deterministic:
the same input always produces the same output bytes.
"""

import os
import stat
from pathlib import Path


def main():
    # Resolve line.txt relative to this script's own directory
    source = Path(__file__).resolve().parent / "line.txt"

    # Output directory: honour MAKEFUN_OUTPUT_DIR or default to /output
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Output file path
    entry = output_dir / "entry.txt"

    # Read the source text (UTF-8) and write to entry.txt
    data = source.read_text(encoding="utf-8")
    entry.write_text(data, encoding="utf-8")

    # Set readable-by-everyone permissions (0644)
    entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()