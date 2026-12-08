"""Office joke entry: a single sentence about office life.

The program writes one office joke to /output/entry.txt and checks
that it fits the competition's character limit.
"""

import os

# The joke itself: one sentence, told in a coworker's voice.
# A reply-all mistake is the one office accident everyone dreads,
# which is what makes the punchline land on the first read.
JOKE_TEXT = (
    "I accidentally hit reply-all to the entire company, so my "
    "promotion now depends entirely on how funny my apology email "
    "turns out to be."
)

# Maximum characters the competition allows for the entry.
CHAR_LIMIT = 199


def entry_text():
    """Return the joke as a single sentence."""
    line = JOKE_TEXT.strip()
    return line


def write_entry():
    """Validate the length and write the joke to the output file."""
    line = entry_text()
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), CHAR_LIMIT)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    write_entry()
