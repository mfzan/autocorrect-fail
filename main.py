#!/usr/bin/env python3
"""Autocorrect Fail — make.fun entry.

The whole entry is a single line of text: a love message whose closing
gets autocorrected into a formal resignation. The program's only job is
to put that exact line, byte for byte, into /output/entry.txt so the
house judge can compare it against the other entries.

Nothing is generated, fetched, or randomised here; the line below is the
entry, written out as-is.
"""

import os

# The entry: one line, a love text that autocorrect turns into a
# resignation letter. The ending was tightened: "xoxo" lands harder
# than spelling the affection out — it proves the sender still thinks
# they are texting their sweetheart, which is the whole joke.
ENTRY = (
    "I love you so much, I can't imagine my life without you \u2014 "
    "please accept this as my two weeks' notice. xoxo"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the entry line to /output/entry.txt, world-readable."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader collects the output as another user (uid 65534), so the
    # file itself must be readable by everyone. Only the file is chmodded
    # here — never the /output directory, which the sandbox owns.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
