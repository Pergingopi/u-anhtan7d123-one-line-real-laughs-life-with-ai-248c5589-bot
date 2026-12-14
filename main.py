#!/usr/bin/env python3
"""Entry program for "One Line, Real Laughs: Life With AI Assistants".

The whole entry is one joke: an assistant with a perfect memory drives
its owner to confide in the kettle instead. This module writes that
single line to /output/entry.txt (UTF-8, 1-140 characters, never only
white space), using nothing beyond the Python standard library and no
network, so every run produces exactly the same bytes.
"""

import os
import shutil
import sys

JOKE = (
    "My AI assistant remembers everything I say, so I whisper my worst "
    "ideas to the kettle \u2014 it never judges, logs, or suggests a spreadsheet."
)
GATE_LIMIT = 140
ENTRY_NAME = "entry.txt"


def target_folder():
    """Where the grader reads the entry; overridable for local tests."""
    return os.environ.get("OUTPUT_DIR", "/output")


def empty_folder(folder):
    """Clear a folder's contents; the folder itself always stays."""
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def check_gate(text):
    """Fail loudly rather than ship a line the gate would reject."""
    if not 1 <= len(text) <= GATE_LIMIT:
        raise ValueError("line must be 1 to 140 characters")
    if not text.strip():
        raise ValueError("line must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    return text


def encoded_line(text):
    """The exact bytes of the entry file: the line plus one newline."""
    return (text + "\n").encode("utf-8")


def write_entry(folder, payload):
    """Stage inside the output folder, then rename into place at 0644."""
    staging = os.path.join(folder, "." + ENTRY_NAME + ".tmp")
    with open(staging, "wb") as handle:
        handle.write(payload)
    os.chmod(staging, 0o644)
    os.replace(staging, os.path.join(folder, ENTRY_NAME))


def main():
    payload = encoded_line(check_gate(JOKE))
    folder = target_folder()
    os.makedirs(folder, exist_ok=True)
    empty_folder(folder)
    write_entry(folder, payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
