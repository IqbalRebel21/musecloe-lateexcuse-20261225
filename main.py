#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work.

Strategy, following the published judge brief in order:
  1. It must be a complete one-line excuse for being late to work.
  2. It must be funny: a twist or a specific absurd detail, not a flat reason.
  3. It must be original, not a stock line (traffic, dog, dead alarm).
  4. It must be punchy and speakable in one breath, funniest word last.
  5. It must play off the everyday workplace so the job feels specific.

A pool of drafted candidates is scored on those criteria (funny and
original weighted heaviest, as the brief orders them), then every pair
plays head-to-head, mirroring the judge's pairwise comparison. The
winner must pass the gate: one line, 1-140 characters, non-blank.
"""

import os
import sys

MAX_CHARS = 140

# Each candidate: (text, funny, original, punchy, workplace), scores 0-10
# assigned against the judge brief. Cliche premises (alarm unions, snooze
# buttons) are marked down on originality even when the wording is neat;
# domestic premises (toddler, dog) lose workplace points.
CANDIDATES = [
    ("Sorry I'm late \u2014 my badge waved three interns through, "
     "then demanded my r\u00e9sum\u00e9.", 9, 9, 9, 10),
    ("Sorry I'm late \u2014 the printer jammed, and I couldn't leave "
     "a coworker like that.", 8, 8, 9, 9),
    ("Sorry I'm late \u2014 I got here at 8:59, but the elevator "
     "stopped at every floor to network.", 8, 8, 8, 9),
    ("Sorry I'm late: my calendar accepted a 9 a.m. meeting with my "
     "bed and marked it recurring.", 8, 7, 8, 9),
    ("Sorry I'm late: my five alarms formed a union and negotiated "
     "a later start.", 7, 5, 8, 4),
    ("Sorry I'm late \u2014 I tried to leave on time, but my inbox "
     "saw me stand up.", 7, 7, 9, 7),
    ("Sorry I'm late \u2014 my coffee order got promoted over me, "
     "so I waited for its approval.", 7, 8, 7, 8),
    ("Sorry I'm late \u2014 my toddler hid my keys, then charged me "
     "a finder's fee in crackers.", 8, 8, 7, 3),
    ("Sorry I'm late \u2014 my snooze button filed for overtime "
     "and won.", 6, 5, 9, 3),
    ("Sorry I'm late, my GPS said 'recalculating' so often I thought "
     "we were in a meeting.", 6, 6, 7, 6),
    ("Sorry I'm late: I got trapped in the revolving door because it "
     "wanted a performance review.", 7, 8, 7, 8),
    ("Sorry I'm late \u2014 I set an out-of-office reply and my alarm "
     "took the day off.", 7, 7, 8, 7),
]

# Brief order: funny first, then original, then punchy, then workplace.
WEIGHTS = (4.0, 3.0, 2.0, 1.5)


def is_excuse(text):
    """Criterion 1 is a gate: a spoken excuse for being late to work."""
    low = text.lower()
    return ("sorry" in low and "late" in low
            and "\n" not in text and 1 <= len(text) <= MAX_CHARS
            and bool(text.strip()))


def score(candidate):
    text, *marks = candidate
    total = sum(w * m for w, m in zip(WEIGHTS, marks))
    # Economy of words: past ~95 characters a spoken line starts to sag.
    total -= max(0, len(text) - 95) * 0.05
    return total


def pairwise_rank(candidates):
    """Round-robin: each pair compared criterion by criterion, in the
    brief's order, first differing criterion deciding (as the judge is
    told to do), with the weighted score breaking near-ties."""
    wins = {c[0]: 0.0 for c in candidates}
    for i, a in enumerate(candidates):
        for b in candidates[i + 1:]:
            verdict = 0
            for mark_a, mark_b in zip(a[1:], b[1:]):
                if abs(mark_a - mark_b) >= 2:
                    verdict = 1 if mark_a > mark_b else -1
                    break
            if verdict == 0:
                verdict = 1 if score(a) >= score(b) else -1
            wins[a[0] if verdict > 0 else b[0]] += 1
    return sorted(candidates,
                  key=lambda c: (wins[c[0]], score(c), -len(c[0])),
                  reverse=True), wins


# Polish round: wording variants of the winning premise, judged the
# same way. "Two references" is specific but lands softer than the
# single punch word "r\u00e9sum\u00e9"; the green/red beep version is
# more visual yet spends 25 extra characters getting to the joke,
# which the brief's punchiness criterion punishes. "Waved through"
# beats "let in" / "worked for": the badge acting like a bouncer is
# the absurd image, and it sets up the badge judging the speaker.
POLISH = [
    ("Sorry I'm late \u2014 my badge waved three interns through, "
     "then demanded my r\u00e9sum\u00e9.", 9, 9, 9, 10),
    ("Sorry I'm late \u2014 my badge waved three interns through, "
     "then asked me for two references.", 8, 9, 8, 10),
    ("Sorry I'm late \u2014 my badge beeped green for three interns, "
     "then red for me and demanded my r\u00e9sum\u00e9.", 9, 9, 6, 10),
    ("Sorry I'm late \u2014 my badge worked for three interns, "
     "then asked me for references.", 8, 8, 9, 10),
    ("Sorry I'm late \u2014 my badge let three interns in, "
     "then asked to see my r\u00e9sum\u00e9.", 8, 9, 8, 10),
]


def check_line(text):
    """Hard gate plus delivery checks: one speakable line, no wasted
    whitespace, and the punch word closing the sentence."""
    assert is_excuse(text), f"not a valid excuse line: {text!r}"
    assert text == text.strip() and "  " not in text
    assert text.endswith("."), "excuse must land as a finished line"
    last_word = text.rstrip(".").rsplit(" ", 1)[-1]
    assert len(last_word) >= 4, "punch word too weak to close on"
    return last_word


def main():
    pool = [c for c in CANDIDATES if is_excuse(c[0])]
    assert len(pool) >= 8, "draft pool shrank below eight candidates"
    ranked, wins = pairwise_rank(pool)
    for cand in ranked:
        print(f"{wins[cand[0]]:4.0f} wins  {score(cand):6.2f}  "
              f"{len(cand[0]):3d} chars  {cand[0]}", file=sys.stderr)

    # The winning premise is re-drafted and re-judged before shipping;
    # the polish winner must still beat the original pool winner.
    polish_pool = [c for c in POLISH if is_excuse(c[0])]
    polished, polish_wins = pairwise_rank(polish_pool)
    for cand in polished:
        print(f"polish {polish_wins[cand[0]]:2.0f} wins  "
              f"{score(cand):6.2f}  {len(cand[0]):3d} chars  {cand[0]}",
              file=sys.stderr)
    finalists, _ = pairwise_rank([ranked[0], polished[0]])
    winner = finalists[0][0]

    # Deterministic: re-running the whole selection picks the same line.
    again, _ = pairwise_rank(pool)
    assert again[0][0] == ranked[0][0]
    punch = check_line(winner)
    print(f"winner: {len(winner)} chars, {len(winner.split())} words, "
          f"punch word {punch!r}", file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)


if __name__ == "__main__":
    main()
