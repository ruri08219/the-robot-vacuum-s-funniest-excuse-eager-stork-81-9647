"""Write the robot vacuum's excuse to /output/entry.txt.

One line, 115 characters, inside the 120-character gate. The vacuum found
the dust bunny under the sofa, looked it in the eye, and let it keep the
apartment — it pays rent in crumbs. Stdlib only; no network.
"""

import os

ENTRY = "I found the dust bunny under the sofa, looked it in the eye, and let it keep the apartment. It pays rent in crumbs."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Gate mirror: single line, 1-120 chars, not only whitespace.

    Fail loudly here instead of writing a file the sealed scorer would
    reject as invalid.
    """
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write one validated line to the gate's output path."""
    validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
