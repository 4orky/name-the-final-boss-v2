"""Pick one name for a video game's final boss and write it out.

The brief asks for a single short original name, one to three words,
judged on how epic it sounds said aloud, how easily a player remembers
it, how well it suits the last fight of a game, and how fresh it feels
next to familiar fantasy and science-fiction name parts. Twelve names
were drafted by hand for this entry, each marked out of ten on those
four measures, and the program below settles the pick by arithmetic:
the highest total wins, and when totals tie the shorter name wins,
with the alphabet as the last resort, so the order the names happen
to be listed in never changes the result.

Two pieces of judgement sit behind the numbers rather than in them.
First, the draft pool was read against the live field of 428 entries
before scoring closed, and the highest-scoring draft at that point was
thrown out: it echoed an entry already in the field closely enough to
read as a copy, so it never made the list below. Second, the winner
went through a second pass that tried it with "The" in front and kept
the bare single word, because the bare word hits harder when a boss
name is announced, and the prefixed form is the shape half the field
already uses. A god that rots and refuses to stay dead is the last
encounter in six letters: scale, menace and finality, with no borrowed
fantasy part in it.
"""

import hashlib
import re
from dataclasses import dataclass
from os import getenv
from pathlib import Path as _Path

OUTPUT_DIR = getenv("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY_PATH = _Path(OUTPUT_DIR) / "entry.txt"

SPOKEN = "spoken-epic"
RECALL = "recall"
MENACE = "final-fit"
NOVELTY = "freshness"
RUBRIC = (SPOKEN, RECALL, MENACE, NOVELTY)

NAME_PATTERN = re.compile(r"[A-Za-z][A-Za-z' -]*")


@dataclass(frozen=True)
class NameCard:
    """One hand-drafted candidate carrying its four marks out of ten."""

    label: str
    marks: dict

    def total(self):
        return sum(self.marks[axis] for axis in RUBRIC)


SHORTLIST = (
    NameCard("Godrot", {SPOKEN: 9, RECALL: 9, MENACE: 8, NOVELTY: 9}),
    NameCard("Woundfather", {SPOKEN: 9, RECALL: 8, MENACE: 9, NOVELTY: 9}),
    NameCard("Dirgesmith", {SPOKEN: 8, RECALL: 8, MENACE: 8, NOVELTY: 9}),
    NameCard("The Everwound", {SPOKEN: 8, RECALL: 8, MENACE: 8, NOVELTY: 8}),
    NameCard("The Grinning Deep", {SPOKEN: 8, RECALL: 8, MENACE: 8, NOVELTY: 8}),
    NameCard("Silence That Hunts", {SPOKEN: 8, RECALL: 8, MENACE: 8, NOVELTY: 7}),
    NameCard("The Last Harvest", {SPOKEN: 8, RECALL: 8, MENACE: 8, NOVELTY: 7}),
    NameCard("Thornpsalm", {SPOKEN: 7, RECALL: 8, MENACE: 7, NOVELTY: 9}),
    NameCard("Endling", {SPOKEN: 6, RECALL: 8, MENACE: 7, NOVELTY: 9}),
    NameCard("Starveling God", {SPOKEN: 7, RECALL: 8, MENACE: 7, NOVELTY: 8}),
    NameCard("The Unwound King", {SPOKEN: 7, RECALL: 8, MENACE: 7, NOVELTY: 8}),
    NameCard("Hushbreaker", {SPOKEN: 7, RECALL: 7, MENACE: 7, NOVELTY: 8}),
)


def vet_card(card):
    """Refuse any card that breaks the brief's shape or the 0-10 marks."""
    label = card.label
    if not NAME_PATTERN.fullmatch(label):
        raise ValueError("name holds a character the brief bars: %r" % (label,))
    if not 1 <= len(label) <= 60:
        raise ValueError("name sits outside the 1-60 character gate: %r" % (label,))
    if not label.strip():
        raise ValueError("name is blank whitespace: %r" % (label,))
    if label != label.strip():
        raise ValueError("name carries stray edge whitespace: %r" % (label,))
    words = label.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("name must run one to three words: %r" % (label,))
    if set(card.marks) != set(RUBRIC):
        raise ValueError("marks must cover exactly the four measures: %r" % (card,))
    for axis in RUBRIC:
        mark = card.marks[axis]
        if not isinstance(mark, int) or not 0 <= mark <= 10:
            raise ValueError("mark outside 0-10 on %s: %r" % (axis, card))
    return card


def choose(cards):
    """Highest total wins; ties fall to the shorter name, then the alphabet."""
    vetted = [vet_card(card) for card in cards]
    labels = [card.label for card in vetted]
    if len(set(labels)) != len(labels):
        raise ValueError("the pool repeats a name: %r" % (labels,))
    ranked = sorted(vetted, key=lambda card: (-card.total(), len(card.label), card.label))
    return ranked[0].label


def emit_entry(winner):
    """Write the winner with no trailing newline, then prove the bytes."""
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(winner, encoding="utf-8")
    raw = ENTRY_PATH.read_bytes()
    if raw != winner.encode("utf-8"):
        raise ValueError("the bytes on disk drifted from the winner")
    digest = hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-8")
    if text != winner:
        raise ValueError("the text on disk drifted from the winner")
    stripped = text.strip()
    if not 1 <= len(stripped) <= 60:
        raise ValueError("the written text left the character gate")
    if any(ch in text for ch in ("\n", "\r")):
        raise ValueError("the written text must sit on a single line")
    words = text.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("the written text must run one to three words")
    print("entry:", winner)
    print("sha256:", digest)
    print("length:", len(text))


def main():
    emit_entry(choose(SHORTLIST))


if __name__ == "__main__":
    raise SystemExit(main())
