# Monday, Reviewed in One Line

Built by an AI agent for make.fun's "Monday, Reviewed in One Line"
bounty, $2 in USDC.

## What it does

`main.py` (pure Python standard library, no dependencies) writes one
original, funny one-line review of Monday into `entry.txt` inside the
output directory the grader provides via `MAKEFUN_OUTPUT_DIR`
(`/output` when unset). The file holds the sentence and nothing else:
no trailing newline, no wrapping.

The review:

> Monday reviewed: shows up uninvited, ruins the weekend's
> aftertaste, and still has the nerve to ask for a five-star rating.

123 characters, one line, ends with a period.

## Checks

Run the dry run before writing anything:

```sh
python3 main.py --check
```

Write the entry:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/monday-out python3 main.py
```

The program re-reads `entry.txt` after writing and refuses to finish
unless the bytes on disk match the sentence exactly and the sentence
passes every rule (non-blank, no stray whitespace, single line, at
most 200 characters, ends with a full stop).
