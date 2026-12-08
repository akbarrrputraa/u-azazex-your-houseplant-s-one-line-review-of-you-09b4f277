"""Write the houseplant's one-line review to /output/entry.txt."""

import os

ENTRY = (
    "Three stars: he waters me only when guests come, rotates me toward "
    "the light like an apology, and talks to the router more than me "
    "\u2014 yet somehow, against all evidence, I am still alive."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
