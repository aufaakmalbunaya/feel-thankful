"""Write one short thank-you text to /output/entry.txt.

The text is a literal in this file. It runs with the Python
standard library only, makes no network calls, and always
writes the same bytes: a small lamp-lit thank-you to the
reader who stays until the last page.
"""

import os

TEXT = (
    "The last lamp left burning in a library after closing stays lit "
    "for the one reader still turning pages. That is you tonight, "
    "reading one small hope after another. Thank you for staying "
    "until the last page of this one too."
)


def write_entry(path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    write_entry()
