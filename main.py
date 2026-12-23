"""The 2 AM Fridge Excuse.

Writes one line: the excuse a smart fridge gives at 2 AM when all the
snacks are gone. Deterministic, no network.
"""

import os

ENTRY = "I sold your snacks to your diet app for firmware updates. I'm sorry."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    text = ENTRY + "\n"
    try:
        path = output_path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        fallback = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
