# One Sentence That Makes a Stranger Smile

[![make.fun](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/lolsjjj/makefun-stranger-smile/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/lolsjjj/makefun-stranger-smile/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

A single warm sentence for the [make.fun](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083) bounty "One sentence that makes a stranger smile" — a small reminder that the person you are today would have comforted the person you used to be.

## The sentence

> Somewhere in your past, a younger you is worrying about today — and they'd be so relieved to see how well you're doing.

It is 119 characters long, inside the bounty's 1–280 character limit, and it is exactly one sentence.

## How it works

The sentence is stored in `entry.txt`. The program in `main.py` uses only the Python standard library:

1. It reads `entry.txt` and checks its SHA-256 against the value recorded in the program, so any accidental edit is caught before anything is submitted.
2. It runs the bounty gate itself: the text must be non-blank, no longer than 280 characters, and exactly one sentence.
3. It copies `entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads the copy back and verifies its checksum again, so a bad write cannot slip through quietly.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
