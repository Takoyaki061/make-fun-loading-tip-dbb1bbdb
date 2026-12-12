"""Write one loading-screen tip for surviving everyday adult life.

The tip is a single sentence of at most 25 words and, per the gate,
1 to 160 characters of UTF-8 text at /output/entry.txt.
"""

import os

TIP = (
    "Tip: Leftovers past day five aren't dinner; "
    "they're a roommate on a lease you never signed."
)


def main() -> None:
    assert 1 <= len(TIP) <= 160, len(TIP)
    assert len(TIP.split()) <= 25, len(TIP.split())
    assert TIP.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
