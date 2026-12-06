"""Entry for make.fun's "One Line, No Mercy: Roast Your Codebase" bounty.

Writes one line roasting a messy codebase to /output/entry.txt.
"""

import os

LINE = (
    "Your utils.py is so big it needs its own utils.py, and the only "
    "documented function in it is the one nobody calls."
)


MAX_CHARS = 180  # the bounty's per-entry character limit


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"entry is {len(LINE)} chars; limit is {MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be a single non-empty line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
