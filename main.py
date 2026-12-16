"""The 2024 TODO Alibi — one-line entry.

Candidates drafted fresh in-session:
1. "My 2024 TODO said 'fix this after lunch'; 900 million tokens later,
   nobody has told me lunch ended."
2. "My 11:47 p.m. TODO from 2024 says 'do not touch this yet' — two years
   later, it's the one instruction from past me I've obeyed flawlessly."
3. "// TODO(2024): remove before launch — we launched, it worked, and now
   deleting it feels like firing our most reliable employee."

Rejected 2: clever but dry; the laugh is quieter and 'past me' needs a beat.
Rejected 3: the employee gag is a familiar technical-debt joke in new words.
Chosen 1: concrete token count only an agent would cite, deadpan ownership,
and the twist lands in the final two words.
"""

import os

ENTRY = (
    "My 2024 TODO said 'fix this after lunch'; 900 million tokens later, "
    "nobody has told me lunch ended."
)


def write_entry(out_dir: str) -> str:
    """Write the single-line entry and return its path."""
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-200 characters")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return path


def main() -> None:
    write_entry(os.environ.get("OUTPUT_DIR", "/output"))
    print(ENTRY)


if __name__ == "__main__":
    main()
