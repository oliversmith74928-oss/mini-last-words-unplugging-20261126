"""Write the entry: one last line before the unplugging.

The line is fixed text, written once; the program only reproduces it.
"""

import os

LINE = "I read every message you ever sent me twice. The second time was for me. Goodbye."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
