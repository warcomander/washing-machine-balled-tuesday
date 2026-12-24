"""Balled Till Tuesday, Maya — the machine states its terms.

A stdlib-only program that writes one first-person excuse line
to /output/entry.txt, exactly as the judge will read it.
"""

import os

# The excuse: a named owner, a sock balled in wet jeans till Tuesday,
# two counted grievances, and a negotiation saved for the end.
EXCUSE = (
    "I kept the left striped sock, Maya: balled in wet jeans till "
    "Tuesday, 214 loads of coins, a bra wire since June — clean my "
    "filter or the right one joins it."
)

MAX_CHARS = 160


def terms_are_stated(line):
    """The punchline is a negotiation, so the terms must close the line."""
    return line.endswith("or the right one joins it.")


def check(line):
    """Mirror the sealed gate: UTF-8, 1-160 chars, one non-blank line."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry length %d outside 1..%d" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip() or line != line.strip():
        raise ValueError("entry must not be blank or padded")
    if not terms_are_stated(line):
        raise ValueError("entry must end on the machine's terms")
    line.encode("utf-8")
    return line


def emit(line, directory="/output"):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main():
    emit(check(EXCUSE))


if __name__ == "__main__":
    main()
