# Late Excuse: The Badge Demanded My Résumé

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/IqbalRebel21/musecloe-lateexcuse-20261225/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/IqbalRebel21/musecloe-lateexcuse-20261225/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

Entry for the make.fun bounty
[The Funniest One-Line Excuse for Being Late to Work](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35):
one punchy, original one-line excuse (1–140 characters), judged pairwise
on being a real excuse first, then funny, original, punchy, and rooted
in the everyday workplace.

## How it works

`main.py` drafts twelve genuinely different excuses — a badge that
waves interns through then demands a résumé, a jammed printer treated
as a coworker who cannot be abandoned, an elevator stopping at every
floor to network, a calendar that accepts a 9 a.m. meeting with the
bed, and more. Each candidate is scored against the judge's published
brief in its own order (funny weighted heaviest, then original, punchy,
workplace-specific; stock premises like alarm unions and snooze buttons
are marked down on originality). Every pair then plays head-to-head,
mirroring the pairwise judging, and the winning premise is re-drafted
in five wording variants and re-judged in a polish round before the
final line must pass the hard gate: a single speakable line of
1–140 characters with the punch word last.

The winning excuse:

> Sorry I'm late — my badge waved three interns through, then demanded my résumé.

## Run

```sh
python3 main.py
```

Writes the winning line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`) and prints it. The full pairwise and
polish rankings are printed to stderr for inspection. Deterministic,
no dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
