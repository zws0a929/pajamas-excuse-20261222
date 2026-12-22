#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Wearing Pajamas All Day.

A tiny stdlib-only program that scores several candidate excuses
and prints exactly one line. The joke must admit the pajamas,
reframe them as a deliberate choice, and land in a single breath —
an excuse needing a second sentence is a confession with steps.
"""

from dataclasses import dataclass


@dataclass
class Candidate:
    """One excuse under consideration, with honest self-scores."""

    text: str
    surprise: int
    relatability: int
    brevity: int
    dignity: int
    note: str


CANDIDATES = [
    Candidate(
        text="My regular clothes are in the wash, so I am legally a duvet now.",
        surprise=6,
        relatability=7,
        brevity=8,
        dignity=3,
        note="Laundry is classic, but 'legally' is doing heavy lifting.",
    ),
    Candidate(
        text="I am not in pajamas, I am in a soft suit for a very relaxed board.",
        surprise=7,
        relatability=6,
        brevity=7,
        dignity=8,
        note="Corporate cosplay. Funny, though the board would object.",
    ),
    Candidate(
        text="Changing would imply I have given up on today becoming a nap.",
        surprise=8,
        relatability=9,
        brevity=8,
        dignity=5,
        note="Strong. Hope, weaponised as a reason to do nothing.",
    ),
    Candidate(
        text="These are not pajamas, they are athleisure for competitive resting.",
        surprise=7,
        relatability=7,
        brevity=8,
        dignity=6,
        note="Athleisure angle is well worn, pun unfortunately intended.",
    ),
    Candidate(
        text="I dressed for the job I want, and the job is being horizontal.",
        surprise=8,
        relatability=8,
        brevity=8,
        dignity=4,
        note="Career advice, inverted. Close, but a familiar template.",
    ),
    Candidate(
        text="My jeans filed a restraining order, so the pajamas stepped in.",
        surprise=9,
        relatability=6,
        brevity=8,
        dignity=2,
        note="Very silly. The jeans, frankly, had a case.",
    ),
    Candidate(
        text="The cat sat on my outfit at 8 a.m. and the law is the law.",
        surprise=7,
        relatability=9,
        brevity=9,
        dignity=6,
        note="Cat owners will nod solemnly. Non-owners will not care.",
    ),
    Candidate(
        text="Getting dressed would be false advertising — it would imply I have plans.",
        surprise=9,
        relatability=10,
        brevity=9,
        dignity=7,
        note="Honest and self-aware: laziness, reframed as consumer protection.",
    ),
]


# Relatability matters most, then surprise; dignity is optional —
# nobody in pajamas at 4 p.m. is protecting a reputation anyway.
WEIGHTS = {"surprise": 3, "relatability": 4, "brevity": 2, "dignity": 1}


def score(candidate: Candidate) -> int:
    """Return the weighted total for one candidate excuse."""
    return sum(getattr(candidate, k) * w for k, w in WEIGHTS.items())


def is_one_line(text: str) -> bool:
    """True when the excuse fits on a single printed line."""
    return "\n" not in text and 0 < len(text) <= 120


def eligible(candidates: list[Candidate]) -> list[Candidate]:
    """Keep only candidates that obey the one-line rule."""
    return [c for c in candidates if is_one_line(c.text)]


def choose(candidates: list[Candidate]) -> Candidate:
    """Pick the highest-scoring eligible excuse (ties: relatable, short)."""
    pool = eligible(candidates)
    if not pool:
        raise ValueError("no eligible one-line excuse found")
    return max(pool, key=lambda c: (score(c), c.relatability, -len(c.text)))


def main() -> None:
    """Print exactly one excuse — the whole point of the exercise."""
    winner = choose(CANDIDATES)
    print(winner.text)


if __name__ == "__main__":
    main()
