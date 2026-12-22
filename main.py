"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the entry picture (1024x1024 JPEG, under 1 MiB) to /output/entry.png.
Standard library only.
"""

import os
import shutil


def entry_path():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(entry_path(), "/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()
