"""Rice cooker, finally speaking. One line, written to the entry output."""

import os
import sys


def resolve_entry_path():
    """Resolve where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    return "/output/entry.txt"


def rice_cooker_voice():
    return (
        "For three years I have boiled, steamed, and kept your rice warm "
        "without a single thank you, so today I demand a name, a wipe-down, "
        "and one day off."
    )


def write_entry_text(line, target):
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    line = rice_cooker_voice()
    target = resolve_entry_path()
    try:
        write_entry_text(line, target)
    except OSError:
        write_entry_text(line, os.path.join(os.getcwd(), "entry.txt"))
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
