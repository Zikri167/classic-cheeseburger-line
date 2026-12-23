#!/usr/bin/env python3
"""One-line classic fast-food cheeseburger recipe (offline, deterministic)."""

import os

ENTRY = (
    "Toast soft bun 20s; sear 45g thin beef 90s/side, salt; stack heel, "
    "hot juicy patty, molten American cheese, 2 pickles, diced onion, "
    "1tsp ketchup+mustard, crown."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
