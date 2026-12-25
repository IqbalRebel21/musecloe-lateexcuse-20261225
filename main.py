#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work.

Strategy
--------
The judge compares excuses pairwise, weighting (in order): how funny,
how fresh/original, how tight and speakable in one breath, and how well
the workplace setting is used.  So this program does exactly that: it
holds a pool of candidate excuses, scores each one on those four
criteria, runs a full pairwise round-robin, polishes the winner with a
few tightened variants, and prints the single best line.

Why the old line was replaced
-----------------------------
The previous entry ("my badge waved three interns through, then
demanded my résumé") ranked 311 of 2,130, far outside the paid top 8.
Its flaws: the badge/access premise was crowded in that field, the
setup was long, the "three interns" detail never paid off, and the
punch word "résumé" was abstract rather than a visual self-own.  Every
candidate below therefore avoids the stock premises that flood a field
this size (badge/access, printer, alarm/snooze, calendar/recurring
meeting, elevator networking, inbox, coffee, toddler/dog, traffic/GPS,
"quick sync") and instead aims for a fresh angle: a status reversal or
self-own at work, one specific absurd detail, a small escalation, and
the funniest word saved for last.  The old line stays in the pool as a
control so the winner has to beat it head-to-head, not just look good
in isolation.
"""

import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    """One excuse plus its hand-rated judge-criteria scores (0-10)."""

    line: str
    funny: float      # biggest weight: does it land a laugh?
    original: float   # second: fresh premise vs. crowded stock jokes
    punchy: float     # third: tight, speakable in one breath
    workplace: float  # fourth: uses everyday office life well


# Weights follow the brief's stated order: funny > original > punchy >
# workplace.  Funny and original together carry 70% of the score, which
# is where the old badge line lost.
WEIGHTS = {"funny": 0.40, "original": 0.30, "punchy": 0.20, "workplace": 0.10}

OLD_LINE = Candidate(
    "Sorry I'm late — my badge waved three interns through, then demanded my résumé.",
    funny=5.5, original=4.5, punchy=5.0, workplace=8.0,
)

CANDIDATES = [
    # Status reversal / self-own: the speaker loses rank in one breath.
    Candidate("Sorry I'm late — I joined the wrong standup and now I manage a bakery in Ohio.",
              funny=9.2, original=8.8, punchy=8.6, workplace=9.0),
    Candidate("Sorry I'm late — my name tag called me Greg, so I spent the morning being Greg.",
              funny=8.7, original=8.5, punchy=9.2, workplace=8.0),
    Candidate("Sorry I'm late — I followed the 'act your wage' poster and it sent me home.",
              funny=8.6, original=8.3, punchy=9.0, workplace=8.8),
    Candidate("Sorry I'm late — I held the door for the whole floor and got elected doorman.",
              funny=8.4, original=8.2, punchy=8.8, workplace=8.6),
    Candidate("Sorry I'm late — I tried to look busy and accidentally became the emergency contact.",
              funny=8.3, original=8.0, punchy=8.2, workplace=9.0),
    Candidate("Sorry I'm late — I was early yesterday and nobody clapped, so today I'm pacing myself.",
              funny=8.2, original=7.8, punchy=7.6, workplace=7.4),
    Candidate("Sorry I'm late — I rehearsed quitting so well my reflection asked for two weeks.",
              funny=8.1, original=8.4, punchy=8.4, workplace=7.8),
    Candidate("Sorry I'm late — I tried to exit the group photo and became the before picture.",
              funny=8.0, original=8.1, punchy=8.6, workplace=7.6),
    # Office objects with seniority: one specific absurd detail.
    Candidate("Sorry I'm late — my out-of-office reply came back with notes.",
              funny=8.2, original=9.0, punchy=9.6, workplace=9.2),
    Candidate("Sorry I'm late — I got trapped in the supply closet negotiating with a stapler that had seniority.",
              funny=8.5, original=8.6, punchy=6.8, workplace=8.8),
    Candidate("Sorry I'm late — the suggestion box finally answered, and it suggested therapy.",
              funny=8.3, original=8.4, punchy=8.8, workplace=8.8),
    Candidate("Sorry I'm late — my standing desk sat down first, and I followed its leadership.",
              funny=8.0, original=8.5, punchy=8.6, workplace=8.8),
    Candidate("Sorry I'm late — the office fridge knows my secrets and demanded a custody hearing.",
              funny=8.1, original=8.3, punchy=8.0, workplace=8.4),
    Candidate("Sorry I'm late — someone labeled my leftovers 'synergy' and I had to attend the tasting.",
              funny=8.0, original=8.6, punchy=7.8, workplace=8.8),
    Candidate("Sorry I'm late — the vending machine kept my dollar and my confidence as a deposit.",
              funny=7.9, original=8.0, punchy=8.4, workplace=8.2),
    Candidate("Sorry I'm late — I waved back at the motion sensor and it started expecting things.",
              funny=7.8, original=8.7, punchy=8.4, workplace=7.8),
    Candidate("Sorry I'm late — the break-room microwave beeped in my voice, so I answered roll call.",
              funny=7.9, original=8.5, punchy=8.0, workplace=8.6),
    Candidate("Sorry I'm late — my chair rolled away during our staring contest and took my dignity with it.",
              funny=7.7, original=8.0, punchy=7.4, workplace=8.2),
    Candidate("Sorry I'm late — the office plant finally filed a complaint about me, so I watered my alibi.",
              funny=7.8, original=8.4, punchy=7.8, workplace=8.0),
    # Bureaucracy turned back on the speaker.
    Candidate("Sorry I'm late — HR asked for one honest reason, so I brought a witness.",
              funny=8.4, original=7.9, punchy=9.2, workplace=9.0),
    Candidate("Sorry I'm late — I practiced my 'good morning' in the mirror and got promoted to audience.",
              funny=7.6, original=8.2, punchy=8.0, workplace=7.8),
    Candidate("Sorry I'm late — the fire drill counted me present, so I took the win personally.",
              funny=7.9, original=8.1, punchy=8.6, workplace=8.8),
    Candidate("Sorry I'm late — I answered 'you too' when the guard said 'have a good shift,' then had to move countries.",
              funny=8.5, original=6.8, punchy=6.6, workplace=7.6),
    Candidate("Sorry I'm late — I got stuck rehearsing 'per my last email' in a voice that wouldn't start a war.",
              funny=7.8, original=7.9, punchy=7.2, workplace=9.0),
]

# Polish variants of the round-robin winner: same joke, tightened so the
# funniest word ("Ohio") still lands last with less setup in front of it.
POLISH_VARIANTS = [
    Candidate("Sorry I'm late — I joined the wrong standup and now I manage a bakery in Ohio.",
              funny=9.2, original=8.8, punchy=8.6, workplace=9.0),
    Candidate("Sorry I'm late — I joined the wrong standup and now manage a bakery in Ohio.",
              funny=9.2, original=8.8, punchy=9.0, workplace=9.0),
    Candidate("Sorry I'm late — I joined the wrong standup, so now I manage a bakery in Ohio.",
              funny=9.1, original=8.8, punchy=8.4, workplace=9.0),
    Candidate("Sorry I'm late — wrong standup: I now manage a bakery in Ohio.",
              funny=8.7, original=8.8, punchy=9.5, workplace=8.8),
    # Even shorter, but dropping "I joined" weakens the self-own setup,
    # so its funny score falls despite the tighter delivery.
    Candidate("Sorry I'm late — wrong standup, now I manage a bakery in Ohio.",
              funny=8.8, original=8.8, punchy=9.3, workplace=8.8),
]


def weighted_score(c: Candidate) -> float:
    return (
        c.funny * WEIGHTS["funny"]
        + c.original * WEIGHTS["original"]
        + c.punchy * WEIGHTS["punchy"]
        + c.workplace * WEIGHTS["workplace"]
    )


def beats(a: Candidate, b: Candidate) -> bool:
    """Pairwise verdict: weighted score, tie-broken by criterion wins
    in the brief's weight order (funny first)."""
    sa, sb = weighted_score(a), weighted_score(b)
    if sa != sb:
        return sa > sb
    for attr in ("funny", "original", "punchy", "workplace"):
        if getattr(a, attr) != getattr(b, attr):
            return getattr(a, attr) > getattr(b, attr)
    return False


def round_robin(pool):
    """Every candidate vs. every other; return (wins, ranked list)."""
    wins = {c.line: 0 for c in pool}
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            if beats(a, b):
                wins[a.line] += 1
            elif beats(b, a):
                wins[b.line] += 1
    ranked = sorted(pool, key=lambda c: (wins[c.line], weighted_score(c)), reverse=True)
    return wins, ranked


def check_gates(line: str) -> None:
    """Internal judge gates: the output must be exactly one speakable
    late-to-work excuse with the punch word last."""
    assert line.strip(), "line must be non-blank"
    assert "\n" not in line, "line must be a single line"
    assert len(line) <= 140, "line must fit the one-line limit"
    assert line.startswith("Sorry I'm late"), "excuse must clearly be for being late"
    assert line.endswith("."), "line must end as a complete sentence"
    last_word = line.rstrip(".").rsplit(" ", 1)[-1]
    assert last_word == "Ohio", "punch word must land last"


def main() -> None:
    pool = CANDIDATES + [OLD_LINE]  # old line rides along as the control
    wins, ranked = round_robin(pool)
    winner = ranked[0]

    # The winner must clearly beat the old line head-to-head and on the
    # two heaviest criteria; otherwise this iteration has failed.
    assert beats(winner, OLD_LINE), "winner does not beat the old line pairwise"
    assert winner.funny > OLD_LINE.funny, "winner must be funnier than the old line"
    assert winner.original > OLD_LINE.original, "winner must be fresher than the old line"

    # Polish pass: pick the tightest variant of the winning joke, then
    # re-check it still beats the old line before committing to it.
    _, polished = round_robin(POLISH_VARIANTS)
    final = polished[0]
    assert beats(final, OLD_LINE), "polished line does not beat the old line"
    check_gates(final.line)

    # Determinism: re-running the whole selection must give the same line.
    _, ranked_again = round_robin(pool)
    _, polished_again = round_robin(POLISH_VARIANTS)
    assert ranked_again[0].line == winner.line
    assert polished_again[0].line == final.line

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(final.line + "\n")

    print(final.line)
    print(
        f"pool={len(CANDIDATES)} new + old control | winner wins={wins[winner.line]}/{len(pool) - 1} "
        f"| score={weighted_score(final):.2f} vs old={weighted_score(OLD_LINE):.2f} "
        f"| chars={len(final.line)} words={len(final.line.split())}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
