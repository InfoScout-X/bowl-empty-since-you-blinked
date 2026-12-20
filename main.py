"""The Funniest Text Your Dog Would Send You.

Gate: /output/entry.txt, UTF-8, 1-160 characters, one line.
"""

import os

ENTRY = (
    "hi. the bowl has been empty since you blinked. also I heard a bag crinkle "
    "three rooms away and I am legally required to investigate. bring cheese."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
