# The Funniest One-Line Late Excuse

[![The Funniest One-Line Late Excuse](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![Rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/tranquilnaturevista-code/funniest-late-excuse/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![Reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/tranquilnaturevista-code/funniest-late-excuse/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for the make.fun bounty
[The Funniest One-Line Late Excuse](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb):
one short text, the funniest single-sentence excuse for being late,
judged pairwise on freshness, tightness, and how sayable it sounds.

## The line

> Sorry I'm late — a street magician made my bus pass disappear, then charged me three dollars to pull it out of my other pocket.

No traffic, no alarm clock, no dog. A concrete culprit (a street
magician), a concrete loss (the bus pass), a concrete price (three
dollars), and the twist saved for the last clause: the pass was in
the speaker's other pocket the whole time, and recovering it cost
real money. It reads like something a person would actually say,
slightly out of breath, at the door.

## How it works

`main.py` is a small deterministic program. It validates the entry
against the gate from the competition kit — UTF-8 text, 1 to 160
characters, not only white space, one line, one sentence — then
writes it to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when
`OUTPUT_DIR` is set), re-reads the file, and validates it again,
failing loudly if anything is off.

## Run

```sh
python3 main.py
# or, to write somewhere else:
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
