"""Placard from 3026: museum wall card for a 2026 TV remote.

Writes exactly one sentence (1-280 chars) to /output/entry.txt.
Deterministic: no randomness, no time, no network, no file reads.
"""

import os

def build_card():
    """Assemble the wall card from its deadpan clauses."""
    clauses = [
        "Recovered from beneath a 2026 sofa cushion,",
        "this infrared remote \u2014 its volume buttons worn smooth,",
        "its mute button pristine \u2014 once commanded a television",
        "from three metres away, a distance its owners considered",
        "unbearable to cross.",
    ]
    return " ".join(clauses)


CARD = build_card()


def validate_card(text):
    """Gate: one sentence, 1-280 chars, non-blank."""
    stripped = text.strip()
    if not 1 <= len(stripped) <= 280:
        raise ValueError("card length %d outside 1-280" % len(stripped))
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("card must be exactly one sentence")
    return stripped


def main():
    card = validate_card(CARD)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        probe = open(out_path, "w", encoding="utf-8")
        probe.close()
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(card)


if __name__ == "__main__":
    main()
