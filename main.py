"""Undoing — a one-line game pitch.

Writes the pitch line for the game "Undoing" to /output/entry.txt,
exactly as the competition requires: one line, at most 140 characters.
"""

import os

TITLE = "Undoing"

LINE = (
    "Undoing: every puzzle you solve deletes the tutorial that taught you "
    "how, so the final level is a game you never learned to play."
)

MAX_CHARS = 140


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"pitch is {len(LINE)} characters, over the {MAX_CHARS} limit"
        )
    if not LINE.strip():
        raise ValueError("pitch must not be blank")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("pitch must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the pitch line")
    print(LINE)
    print(f"{TITLE}: {len(LINE)} characters written to {path}")


if __name__ == "__main__":
    main()
