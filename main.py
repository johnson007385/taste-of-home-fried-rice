#!/usr/bin/env python3
"""Soy Around the Edge — one home recipe line, one trick.

Deterministic, stdlib only: writes the fixed entry line to
/output/entry.txt, asserting the competition gate (UTF-8 text,
1-200 characters, not only whitespace, a single line).
"""

import os

ENTRY = (
    "Dad's fried rice: cold day-old rice, a screaming-hot wok, "
    "soy sauce poured around the hot edge so it caramelises and "
    "smokes — plus one extra egg, because someone always "
    "'just tastes' half the pan."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    # The brief: a named dish and the one trick that makes it home.
    assert "fried rice" in ENTRY
    assert "soy sauce poured around the hot edge" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
