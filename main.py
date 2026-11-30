"""One-Line Language Roast entry (make.fun program/v1).

Writes a single-line roast of JavaScript to /output/entry.txt.

The roast is a fixed, deterministic string: no network, no randomness,
no input files, no secrets. Before writing, the program self-verifies
the competition gate: the text must be UTF-8, 1 to 160 characters,
a single line, and not only whitespace.
"""

import os
import sys

ROAST = (
    "JavaScript lets anything be anything \u2014 [] + [] is an empty string, "
    "[] + {} is '[object Object]' \u2014 including, inevitably, "
    "a mistake in production."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def verify(text: str) -> None:
    """Check the gate limits; exit non-zero with a reason on failure."""
    if not text or not text.strip():
        sys.exit("gate failed: entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"gate failed: entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        sys.exit("gate failed: entry is not a single line")
    text.encode("utf-8")  # raises if not valid UTF-8


def main() -> None:
    verify(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST)
    print(f"wrote {OUTPUT_PATH} ({len(ROAST)} chars)")
    print(ROAST)


if __name__ == "__main__":
    main()
