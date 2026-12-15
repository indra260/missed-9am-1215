"""Missed the 9 AM Call — the excuse, in one line.

He was not late to a call. He was punctual to the wrong one, and six
strangers now think he is a very agreeable man.
"""

import os

EXCUSE = (
    "Sorry — I joined a 9am call, just last week's link. "
    "Six strangers got 20 minutes of my best nodding."
)

LIMIT = 120  # gate: UTF-8 text of 1 to 120 characters


def validate(text: str) -> None:
    """Fail loudly if the line would not pass the sealed gate.

    Explicit raises, not asserts: ``python3 -O`` strips asserts, and
    the gate check must survive however the grader launches this.
    The beat checks keep the wrong-link setup and the nodding punch
    from quietly decaying into a generic missed-call excuse.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("excuse is blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be one line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"{len(text)} chars, gate allows 1-{LIMIT}")
    text.encode("utf-8")
    for beat in ("joined a 9am call", "last week's link", "Six strangers"):
        if beat not in text:
            raise ValueError(f"excuse lost its beat: {beat}")
    if not text.endswith("20 minutes of my best nodding."):
        raise ValueError("the nodding punch must land last")


def main() -> None:
    validate(EXCUSE)
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
