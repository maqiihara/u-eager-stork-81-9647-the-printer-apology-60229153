"""The Printer Apology — writes one funny one-line apology from a printer
to /output/entry.txt (locally: $MAKEFUN_OUTPUT_DIR/entry.txt)."""

import os

ENTRY = (
    "Sorry I jammed on page 47. Your paper was cheap, the staple was armed, "
    "and your 'urgent' wasn't my emergency."
)


def validate(text):
    """Mirror the sealed gate: UTF-8 text of 1-120 characters, not only
    whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not any(ch.isalnum() for ch in text):
        raise ValueError("entry must contain at least one letter or digit")
    if any(ord(ch) < 32 and ch not in "\t\n" for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
