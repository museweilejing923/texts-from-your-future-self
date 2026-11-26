"""Texts from your future self: one line, checked twelve ways, then saved.

This script carries a single candidate text message and a table of
twelve named rules. The rules run in order; the first one that fails
prints its reason to stderr and the process exits 1 without writing
anything, so a bad line can never become an entry. A line that passes
all twelve is written exactly as it stands to /output/entry.txt.

Nothing here depends on the outside world: no network calls, no
random numbers, no clock reads. Run it twice and the file is identical.
"""

import sys

MAX_LEN = 200
DEST = "/output/entry.txt"

# The entry is built from its two halves so each half stays readable on
# its own line; joining them with one space gives the exact submitted
# sentence, 105 characters against the 200 limit.
_OPENING = "Future you here. Good news: we finally learned to cook."
_CLOSING = "Bad news: the smoke alarm is now our dinner bell."
ENTRY = _OPENING + " " + _CLOSING

STALE_ANGLES = ("broke", "tired")
TWIST_MARKERS = ("good news", "bad news")
MIN_WORDS = 4


def reject(why):
    """Report one failed rule on stderr; the caller treats it as fatal."""
    print("rejected: " + why, file=sys.stderr)
    return False


def check_not_blank(line):
    if line == "" or line.strip() == "":
        return reject("entry is blank")
    return True


def check_length(line):
    if len(line) > MAX_LEN:
        return reject("entry is %d chars, over the %d limit" % (len(line), MAX_LEN))
    return True


def check_edges(line):
    if line != line.strip():
        return reject("entry has leading or trailing space")
    return True


def check_no_control(line):
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            return reject("entry contains a control character")
    return True


def check_single_line(line):
    if "\n" in line or "\r" in line:
        return reject("entry spans more than one line")
    return True


def check_spacing(line):
    if "  " in line:
        return reject("entry has a double space")
    return True


def check_has_letters(line):
    for ch in line:
        if ch.isalpha():
            return True
    return reject("entry has no letters")


def check_word_count(line):
    if len(line.split()) < MIN_WORDS:
        return reject("entry has fewer than four words")
    return True


def check_future_voice(line):
    if "future" not in line.lower():
        return reject("entry is not written as the future self")
    return True


def check_twist(line):
    lowered = line.lower()
    found = [marker for marker in TWIST_MARKERS if marker in lowered]
    if len(found) != len(TWIST_MARKERS):
        missing = [m for m in TWIST_MARKERS if m not in found]
        return reject("entry is missing the %s turn" % " and ".join(missing))
    return True


def check_no_stale_angle(line):
    lowered = line.lower()
    for angle in STALE_ANGLES:
        if angle in lowered:
            return reject("entry leans on the stale %r angle" % angle)
    return True


def check_full_stop(line):
    if not line.endswith("."):
        return reject("entry must end with a full stop")
    return True


# Rules run in this order: shape first, then voice and twist, then the
# ending. The order only decides which rejection is reported first; a
# line has to survive every rule to reach the output file.
RULES = [
    # Shape: a clean, short, single line of real words.
    ("not-blank", check_not_blank),
    ("edges", check_edges),
    ("length", check_length),
    ("spacing", check_spacing),
    ("single-line", check_single_line),
    ("no-control", check_no_control),
    ("has-letters", check_has_letters),
    ("word-count", check_word_count),
    # Voice: it has to read as the future self, with the two-sided twist.
    ("twist", check_twist),
    ("future-voice", check_future_voice),
    ("no-stale-angle", check_no_stale_angle),
    # Ending: a text message ends with a full stop.
    ("full-stop", check_full_stop),
]


def apply_rules(line):
    """Run every rule in RULES; stop at the first rejection."""
    for _label, rule in RULES:
        passed = rule(line)
        if not passed:
            return False
    return True


def main():
    if not apply_rules(ENTRY):
        sys.exit(1)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), DEST))
    return 0


if __name__ == "__main__":
    main()
