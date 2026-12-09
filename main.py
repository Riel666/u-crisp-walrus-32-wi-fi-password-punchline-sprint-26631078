#!/usr/bin/env python3
"""Write one line for "Wi-Fi Password Punchline Sprint" to /output/entry.txt.

The line is "The Note Under the Router": a one-line joke about Wi-Fi passwords. 133 characters,
inside the competition gate of 1-140 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Our Wi-Fi password is taped under the router beside the spare key and the safe code, so guests get online and burglars get the house."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
