"""Write one fixed excuse line to entry.txt.

The output path resolves in order: MAKEFUN_OUTPUT_DIR, OUTPUT_PATH,
a command-line argument, then /output/entry.txt.
"""
import os
import sys
from pathlib import Path

ENTRY = "The printer saw the file name with 'FINAL' in it and decided it wasn't ready for that kind of commitment."


def resolve_output_path():
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return Path(makefun_dir) / "entry.txt"
    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return Path(output_path)
    script_path = Path(sys.argv[0]).resolve()
    for arg in sys.argv[1:3]:
        if not arg:
            continue
        candidate = Path(arg)
        if candidate.resolve() == script_path:
            continue
        if candidate.is_dir():
            return candidate / "entry.txt"
        return candidate
    return Path("/output/entry.txt")


def main():
    output = resolve_output_path()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
