# AGENT.md

Entry for make.fun competition `u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163`
("The Funniest Excuse for Skipping a Meeting").

## What it does

`main.py` (Python standard library only — `import os` only) writes a single
one-line excuse for skipping a pointless work meeting to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The line is
200 characters or fewer, UTF-8, and not only whitespace.

## Run it

```sh
python3 main.py
```

## Files

- `main.py` — the entry program.
- `README.md` — description and run instructions.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet (Solana).
