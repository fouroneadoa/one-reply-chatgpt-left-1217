#!/usr/bin/env python3
"""Even ChatGPT Left.

Writes the one reply that ends any group-chat argument to the output
directory: entry.txt (the gate file) and output.txt (a byte-identical
copy), honouring MAKEFUN_OUTPUT_DIR first, then OUT_DIR, then /output.
"""

import os

MESSAGE = (
    "I asked ChatGPT; it sided with both of you, charged me $20, "
    "and left. We're officially too much."
)


MAX_WORDS = 25
MAX_CHARS = 280


def word_count(text):
    return len(text.split())


def validate(text):
    assert text.strip(), "message must not be blank"
    assert word_count(text) <= MAX_WORDS, "message exceeds 25 words"
    assert 1 <= len(text) <= MAX_CHARS, "message outside gate length"
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    payload = (validate(MESSAGE) + "\n").encode("utf-8")
    for filename in ("entry.txt", "output.txt"):
        with open(os.path.join(directory, filename), "wb") as handle:
            handle.write(payload)


if __name__ == "__main__":
    main()
