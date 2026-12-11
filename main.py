#!/usr/bin/env python3
"""Write the one-line Dog Yelp entry to entry.txt.

The competition allows a single line of at most 199 characters, so the
entry is validated before anything touches disk. The file is written
atomically: content goes to a temporary file in the output directory
first and is then moved into place with os.replace, so a reader can
never observe a half-written entry.txt.
"""

import os
import tempfile

ENTRY = "4/5: He does my voice in baby talk whenever I stare at the fridge, and somehow I only ever beg for cheese. Wrong voice. Real cheese. Would live here again."

MIN_LENGTH = 1
MAX_LENGTH = 199


def validate(entry):
    """Reject anything that is not exactly one line of 1-199 characters."""
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line without line breaks")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def write_atomically(output_dir, filename, content):
    """Write content to output_dir/filename via a temp file + os.replace."""
    os.makedirs(output_dir, exist_ok=True)
    final_path = os.path.join(output_dir, filename)
    fd, temp_path = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp_path, final_path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise
    return final_path


def main():
    entry = validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_atomically(output_dir, "entry.txt", entry + "\n")


if __name__ == "__main__":
    main()
