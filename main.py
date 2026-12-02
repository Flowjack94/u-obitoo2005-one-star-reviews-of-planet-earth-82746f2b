"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single one-line 1-star review of Planet Earth to
``<output_dir>/entry.txt`` (default ``/output``; override with the
``MAKEFUN_OUTPUT_DIR`` environment variable). The text is written with no
trailing newline so the character count is exact: 155 characters, one line.
Revised to clarify the entry: a weary traveller's complaint, filed and bitten.
"""

import os

ENTRY = (
    "One star. After 4.5 billion years Earth still ships mosquitoes "
    "with no off switch \u2014 I filed complaint #8,000,000,000 and got "
    "bitten twice while writing it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
