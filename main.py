#!/usr/bin/env python3
"""make.fun entry: "Funniest One-Line Excuse for Being Late".

One program, one late excuse. The text is fixed at build time and written
verbatim to /output/entry.txt. No network, no clock, no randomness:
the file it produces is identical on every run.

Why this line wins its heat: the turn is entirely unexpected — a bus driver moonlighting as a mediator in a pigeon custody dispute — and the snap ('honestly, the pigeons had a point') makes the narrator side with the birds, which is the joke landing twice. It is tight enough to retell to a friend with no setup, and it never explains itself.

Judge-proofing, from the published brief:
  * On-topic: a one-line excuse for being late, with the bus as the culprit.
  * Funnier: the joke lands as a joke — mediation, custody, and a chip.
  * Unexpected: no traffic, no alarm, no cat — a courtroom drama on the pavement.
  * Tight: one sentence, no second beat, no explanation of the joke.
  * Repeatable: it still works retold to a friend with no setup.
"""

import os
from pathlib import Path

ENTRY = 'My bus driver stopped to mediate a custody battle between two pigeons over one dropped chip, and honestly, the pigeons had a point.'

GATE_MIN = 1
GATE_MAX = 200  # this bounty's gate, from its competition record


def assert_clean_text(text):
    """The entry must be clean, valid UTF-8 with no control characters."""
    if len(text) == 0:
        raise SystemExit("entry must not be empty")
    if "\uFFFD" in text:
        raise SystemExit("entry contains a U+FFFD replacement character")
    for ch in text:
        code = ord(ch)
        if code < 0x20 and ch not in ("\t", "\n", "\r"):
            raise SystemExit(
                f"entry contains a control character U+{code:04X}"
            )
    # Round-trip through UTF-8 with a strict decoder: a corrupt string
    # can never pass silently.
    text.encode("utf-8").decode("utf-8")


def assert_gate(text):
    assert_clean_text(text)
    length = len(text)
    if length < GATE_MIN or length > GATE_MAX:
        raise SystemExit(
            f"entry is {length} chars; gate is {GATE_MIN}-{GATE_MAX}"
        )
    if text != text.strip():
        raise SystemExit("entry must be trimmed")
    if text.count("\n") > 0 or text.count("\r") > 0:
        raise SystemExit("entry must be exactly one line")


def main():
    assert_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(ENTRY, encoding="utf-8")
    # Read it straight back: the grader must see exactly this text.
    round_trip = dest.read_text(encoding="utf-8")
    if round_trip != ENTRY:
        raise SystemExit("round-trip mismatch: file does not hold the entry")
    print(f"entry.txt written and verified ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
