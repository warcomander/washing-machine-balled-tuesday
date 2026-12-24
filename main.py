"""Balled Till Tuesday, Maya — terms stated by the machine itself.

The program emits exactly one first-person excuse line into
/output/entry.txt.  The sealed judge reads that file, so the line
is validated before it is written: a single non-blank line, at
most 160 characters, valid UTF-8, closing on the negotiation.
"""

import os

# The hostage is the left striped sock.  The grievances are counted
# (214 loads of coins, a bra wire lodged since June) and the sock
# spent the weekend balled inside wet jeans, so the machine keeps
# it until the filter gets cleaned — otherwise the right sock
# joins the left one in the seal.
EXCUSE = (
    "I kept the left striped sock, Maya: balled in wet jeans till "
    "Tuesday, 214 loads of coins, a bra wire since June — clean my "
    "filter or the right one joins it."
)

CHAR_LIMIT = 160
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
CLOSING_TERMS = "or the right one joins it."


def validate(line):
    """Mirror the sealed gate before anything reaches disk."""
    if not isinstance(line, str):
        raise TypeError("the excuse must be text, not %r" % type(line))
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise ValueError(
            "excuse length %d outside the 1..%d window"
            % (len(line), CHAR_LIMIT)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on a single line")
    if line != line.strip() or not line.strip():
        raise ValueError("the excuse must not be blank or padded")
    if not line.endswith(CLOSING_TERMS):
        raise ValueError("the line must close on the machine's terms")
    # The joke only lands with a named owner and counted evidence:
    # Maya, the Tuesday jeans, the 214 coin loads, the June wire.
    for anchor in ("Maya", "till Tuesday", "214 loads", "since June"):
        if anchor not in line:
            raise ValueError("the excuse lost its anchor: %s" % anchor)
    line.encode("utf-8")
    return line


def write_entry(line, directory=OUTPUT_DIR):
    """Write the validated line plus one trailing newline."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main():
    write_entry(validate(EXCUSE))


if __name__ == "__main__":
    main()
