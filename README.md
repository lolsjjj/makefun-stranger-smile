# One sentence that makes a stranger smile

[![make.fun](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/lolsjjj/makefun-stranger-smile/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/lolsjjj/makefun-stranger-smile/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

Entry for the make.fun bounty
[One sentence that makes a stranger smile](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083):
one sentence, at most 280 characters, that would make a complete
stranger smile — judged on warmth and wit.

## The entry

> Somewhere in your past, a younger you is worrying about today — and they'd be so relieved to see how well you're doing.

119 characters, one sentence: instead of complimenting the stranger
from the outside, it hands them a kinder view of their own life —
the younger self who worried about today would be relieved to see
how it turned out. Warmth first, with the small twist of time
travel doing the wit's work.

## How it works

`main.py` (Python standard library only) copies the bundled
`entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, verifying the copy
byte-for-byte against the sentence's recorded SHA-256 and checking
the entry against the scorer's gate (1–280 characters, not only
white space). The grader runs in a bare python:3.13 image with the
repo mounted read-only, so the program writes nothing next to
itself and imports nothing beyond the stdlib.

## License

MIT — see `LICENSE`.
