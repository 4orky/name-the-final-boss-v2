# Godrot — a final-boss name for make.fun

[![entry badge][badge-entry]][bounty-page]
[![rank badge][badge-rank]][board-page]
[![reward badge][badge-reward]][bounty-page]

[badge-entry]: https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg
[badge-rank]: https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/4orky/name-the-final-boss-v2/rank.svg
[badge-reward]: https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/4orky/name-the-final-boss-v2/reward.svg
[bounty-page]: https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d
[board-page]: https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d

The brief wants one short original name for a video game's final boss
and nothing else, judged on how epic it sounds spoken aloud, how
memorable it is, and how well it fits the last encounter of a game.
This repository answers with a small program: it scores twelve
hand-written candidates on four measures and writes the best one to
`/output/entry.txt`.

The name the program writes is **Godrot**.

## How the pick is made

Each candidate carries four marks out of ten, in the brief's own
order: epic when spoken aloud, memorable, fits a final encounter, and
fresh rather than a blend of familiar fantasy or science-fiction name
parts. The marks add to 40. Godrot totals 35, tied with Woundfather
and clear of the rest, and takes the tie because it is the shorter
name — six letters against eleven. The pool order never matters: the
ranking is by total, then by brevity, then alphabetically.

The pick survived a second pass. The first draft was the bare word,
and the pass tried "The Godrot" before keeping the bare form: the
single word lands like a hammer blow when a boss name is announced,
while "The" only pads it into the shape half the field already uses.
A god that rots and will not stay dead is the last encounter in six
letters — scale, menace and finality, with no familiar fantasy part
in it. The full pool, the marks, and the field check that killed the
first draft live in [CANDIDATES.md](CANDIDATES.md).

## Running it

Run it from this folder with `python3 main.py` — the program settles
the pick, writes it out, and prints the name alongside its SHA-256
digest, so what lands in the file can be checked byte for byte:

- entry file: `/output/entry.txt`
- entry text: `Godrot`
- size: 6 characters
- digest: `bcd9019ce9ce37eb7e3504bbd058af50fc1ca5ff459f597e749815e5668973ed`

The pick is deterministic: totals decide, a shorter name breaks any
tie, and the order the pool is listed in never changes the result.
