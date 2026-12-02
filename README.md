# The Houseplant's Complaint, One Line

A deadpan text message from a thirsty houseplant to its owner after
a week without water. The plant, dry and done negotiating, has
drafted its will: the spider plant inherits the window, the owner
gets nothing.

## What it does

`main.py` (Python 3.13, standard library only) writes exactly one
line to `/output/entry.txt`:

> I've drafted my will. The spider plant gets the window. You get nothing.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

## Gate compliance

- 72 characters (line itself, excluding the trailing newline) — within 1–140.
- 13 words — within the 20-word cap.
- Not only whitespace; deterministic — the same line every run, byte for byte.
- Writes **only** to the absolute path `/output/entry.txt` (with
  `os.makedirs('/output', exist_ok=True)`), never to a relative path,
  so it runs cleanly when the source tree is mounted read-only.
