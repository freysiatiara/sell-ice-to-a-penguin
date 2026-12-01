"""Sell ice to a penguin in one line.

Writes the chosen pitch to the output file required by the competition.
Standard library only; no network, no subprocesses, no file tricks.
"""

import os

ENTRY = (
    "This isn't ice \u2014 it's a mirror that never fogs. "
    "It's the only way you'll ever see how good you look "
    "in the tuxedo you never take off."
)


def resolve_output_path():
    """ENTRY_OUTPUT wins; otherwise OUTPUT_DIR or MAKEFUN_OUTPUT_DIR
    plus entry.txt; otherwise the default /output/entry.txt."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    text = ENTRY
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single clean line")
    if len(text) > 199:
        raise ValueError(
            "entry is %d characters, over the 199-character limit" % len(text)
        )
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
