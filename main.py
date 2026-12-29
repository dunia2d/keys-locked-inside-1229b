"""Entry for make.fun bounty: Your Keys Locked Themselves Inside - One-Sentence Excuse.

The program writes exactly one sentence -- the excuse the keys themselves
would make for locking themselves inside -- to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace,
so the sentence is kept comfortably inside that limit.
"""

import os

ENTRY = (
    "We heard you tell the neighbour the spare key was 'definitely "
    "somewhere safe,' so frankly we locked ourselves in just to see "
    "how that story ends."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable (e.g. dev machine).
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
