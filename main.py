#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (1-200 chars, UTF-8) to /output/entry.txt: what the
wallet honestly says the day after payday, in its own voice.
"""
import os

ENTRY = (
    "I was fat for six hours. Then rent took half, his cousin's wedding "
    "envelope took a quarter, and the rest died at 11:58 p.m. on a flash "
    "sale for shoes he already owns in black, twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only entries inside the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    text = ENTRY
    assert text.strip(), "entry must not be whitespace-only"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be one line"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
