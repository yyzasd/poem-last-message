#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

The poem is held as a string constant and written to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set). The sealed gate
requires 1-1000 characters of UTF-8 text, not only white space.
"""

import os
import sys

POEM = """In the junk drawer, under rubber bands
and a tangle of chargers for phones already gone,
the old one still holds a charge.
I plug it in. The screen wakes, the color of a January window,
and there it is, open in the compose box --
the message I typed the night the bus left
with your seat empty, my thumb over send
for three whole stops, until the road ran out.

I never told you I kept the ticket stub,
your name in my handwriting on the back,
folded into the pocket of a coat
I still wear when the weather turns.
I never told you the spare key is still taped
under the flowerpot by the door you stopped using,
or that I water the plant you left behind
every Sunday, out of habit, out of spite.

The drawer sticks when I pull it. Some things
only open halfway. The phone asks for a password
I no longer remember, and behind the glass
the words wait, addressed to a house
that isn't ours anymore.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = POEM
    if not (1 <= len(text) <= 1000):
        print(f"poem is {len(text)} characters, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("poem is only white space", file=sys.stderr)
        return 1
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"poem is not valid UTF-8 text: {exc}", file=sys.stderr)
        return 1

    with open(path, "wb") as f:
        f.write(encoded)

    # Round-trip check: what we wrote must read back byte-identical.
    with open(path, "rb") as f:
        if f.read() != encoded:
            print("round-trip check failed: file differs from poem", file=sys.stderr)
            return 1

    print(f"wrote {len(text)} characters ({len(encoded)} bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
