"""The Solana One-Liner Open.

A deterministic program (Python standard library only, no network,
no randomness, no wall-clock) that writes a single one-line pitch
for the Solana network to someone who has never used it, to
/output/entry.txt and verifies the write by reading the file back
and comparing it byte for byte.
"""

import os

LINE = (
    "A donation on Solana reaches the family it was meant for the "
    "same afternoon, and its receipt is public, so anyone can see "
    "it arrived."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the line against the competition gate (1-200 chars)."""
    if not text:
        raise ValueError("line must not be empty")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if len(text) > 200:
        raise ValueError("line is %d characters, over the 200 limit" % len(text))
    if text.endswith(("\n", "\r")):
        raise ValueError(
            "line must not end with a trailing newline: the entry file "
            "holds exactly the line, with no newline at the end"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line with no newline characters")
    if any(ord(char) < 32 for char in text):
        raise ValueError("line must not contain control characters")
    if any(ord(char) == 127 for char in text):
        raise ValueError("line must not contain the DEL character")
    if "<!--" in text or any(
        text[index] == "<" and text[index + 1].isalpha()
        for index in range(len(text) - 1)
    ):
        raise ValueError("line must not contain HTML markup")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    return text


def main():
    text = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not hold the line")
    print(text)


if __name__ == "__main__":
    main()
