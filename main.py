"""Write one fixed excuse line to entry.txt.

The program always writes the same single line, exactly 105 bytes of
UTF-8 with no trailing newline, no matter how it is invoked. It is
deterministic and stdlib-only: no clock, no randomness, no network.

The output path resolves in order: MAKEFUN_OUTPUT_DIR, OUTPUT_PATH,
a command-line argument, then /output/entry.txt.
"""
import os
import sys
from pathlib import Path

ENTRY = "The printer saw the file name with 'FINAL' in it and decided it wasn't ready for that kind of commitment."


def resolve_output_path():
    script_path = Path(sys.argv[0]).resolve()
    makefun_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if makefun_dir:
        target = Path(makefun_dir) / "entry.txt"
        if target.resolve() != script_path:
            return target
    output_path = (os.environ.get("OUTPUT_PATH") or "").strip()
    if output_path:
        target = Path(output_path)
        if target.resolve() != script_path:
            return target
    for arg in sys.argv[1:3]:
        if not arg or not arg.strip():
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
    # write_bytes keeps the output byte-exact: no newline is added and no
    # newline translation can occur on any platform.
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
