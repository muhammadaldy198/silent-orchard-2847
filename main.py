"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself the sticky note will remind me, then at 9:03 I find "
    "it stuck to my shoe, still confident."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
