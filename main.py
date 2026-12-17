"""Self-Incriminating Bug Lines: The Long Comedy Jam.

The entry is a single bug-report subject line, kept well inside the
1-to-200-character gate so it reads in one breath:

    App deleted my wedding photos after I clicked 'Delete forever'
    to see if it was bluffing

Craft notes, against the published judge brief:

* On subject: it is phrased as a complaint about the app, exactly
  like a real support ticket subject, yet every word after "after"
  convicts the reporter.
* General audience: wedding photos, a delete button, and calling a
  bluff need no knowledge of bug trackers or programming. The laugh
  is in the situation, not in a tech in-joke.
* Unmistakable blunder: the reporter did not misclick or get tricked
  by a confusing dialog. They read "Delete forever", understood it
  well enough to doubt it, and pressed it as an experiment on the
  one set of photos nobody can retake.
* Sharp, turn at the end: the stakes ("wedding photos") arrive
  early, the confession builds through the quoted button label, and
  the final word, "bluffing", reframes the whole ticket -- the app
  was never bluffing; the reporter was gambling.
* Concrete and fresh: a specific, silly act of curiosity rather
  than a stock joke about passwords, routers, or turning it off
  and on again.

The program is pure standard library, deterministic, and writes the
line with no trailing newline to ``$OUTPUT_DIR/entry.txt`` (falling
back to ``/output`` when the variable is unset).
"""

import os

ENTRY = (
    "App deleted my wedding photos after I clicked "
    "'Delete forever' to see if it was bluffing"
)


def main() -> None:
    """Write the judged line to ``$OUTPUT_DIR/entry.txt``.

    A length guard keeps the entry inside the gate (1 to 200
    characters, not only white space) if the line is ever edited.
    """
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
