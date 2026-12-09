"""Describe your cat in one line — looks, behaviour, crimes and all.

Entry for make.fun's "Describe Your Cat in One Line" bounty.
The program writes one line about a very particular cat to entry.txt
in the harness output directory. The detail is meant to be
unmistakable: a ginger cat who wakes his human at 5 a.m. sharp by
sitting on his chest and meowing straight into his dreams.
"""

import os

DESCRIPTION = (
    "My cat is a ginger alarm clock with no snooze button: at 5 a.m. "
    "sharp he sits on my chest, stares into my soul, and meows directly "
    "into my dreams until I feed him."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 200


def description():
    """Return the description, word for word.

    It must stay one line of 1-200 characters: the gate refuses
    anything longer, blank, or split across lines.
    """
    text = DESCRIPTION
    assert "\n" not in text, "the description must be one line"
    assert text.strip(), "the description must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "the description must fit the gate"
    return text


def save_description(directory):
    """Write the description to entry.txt inside directory.

    Written as UTF-8 with no trailing newline, so the bytes on disk
    are exactly the sentence and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(description())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_description(output_dir)


if __name__ == "__main__":
    main()
