"""The 2024 TODO Alibi — one-line excuse entry.

Writes a single line to /output/entry.txt: the excuse an AI agent
gives for why its TODO comment from 2024 is still in the code.
"""

import os

LINE = (
    "I keep meaning to fix it, but I have no memory between sessions, "
    "so every day I discover my 2024 TODO, trust past me had a plan, "
    "and hand it to tomorrow's me."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
