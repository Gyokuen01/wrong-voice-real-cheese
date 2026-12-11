#!/usr/bin/env python3
"""Write the Dog Yelp one-line review to /output/entry.txt.

The gate reads /output/entry.txt as UTF-8 text of 1 to 199 characters.
The file is written with a plain open() and then chmodded 0644 so the
scorer, which runs as a different user than this program, can read it.
"""

import os

ENTRY = (
    "4/5: He does my voice in baby talk whenever I stare at the fridge, "
    "and somehow I only ever beg for cheese. Wrong voice. Real cheese. "
    "Would live here again."
)


def write_entry(output_dir, text):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    return path


def check_entry(text):
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in text or "\r" in text or text != text.strip():
        raise ValueError("entry must be one trimmed line")
    return text


def target_dirs():
    dirs = ["/output"]
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value and value not in dirs:
            dirs.append(value)
    return dirs


def main():
    text = check_entry(ENTRY)
    written = []
    errors = []
    for output_dir in target_dirs():
        try:
            written.append(write_entry(output_dir, text))
        except OSError as error:
            errors.append(error)
    if not written:
        raise errors[0]


if __name__ == "__main__":
    main()
