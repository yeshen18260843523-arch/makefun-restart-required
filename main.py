"""Restart Required to Update: The Honest One-Line Popup entry: one line, at most 199 characters."""

import os

SENTENCE = "Restart required: this update sat quietly for nine days, then picked the exact minute your 40 unsaved tabs finally made sense — you have 10 minutes to save everything, starting now."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 199):
        raise ValueError("entry must be 1-199 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    if not text.startswith("Restart required"):
        raise ValueError('entry must start with "Restart required"')
    if "40 unsaved tabs" not in text:
        raise ValueError('entry must contain "40 unsaved tabs"')
    text.encode("utf-8")
    return True


def main():
    validate(SENTENCE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
