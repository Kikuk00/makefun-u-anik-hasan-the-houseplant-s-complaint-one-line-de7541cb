"""The Houseplant's Complaint, One Line.

Writes one text message from a thirsty houseplant to its owner
after a week without water, to /output/entry.txt.

Gate: 1-140 characters, at most 20 words, not only whitespace.
The program writes ONLY to the absolute path /output/entry.txt,
never to a relative path, so it works when the source tree is
mounted read-only in the grader sandbox.
"""

import os

LINE = "I've drafted my will. The spider plant gets the window. You get nothing."

# Gate checks before writing.
assert LINE.strip(), "line must not be only whitespace"
assert 1 <= len(LINE) <= 135, f"line is {len(LINE)} chars, must be 1-135"
assert len(LINE.split()) <= 20, f"line has {len(LINE.split())} words, max 20"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
