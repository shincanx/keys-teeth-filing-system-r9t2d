"""Teeth Are Not a Filing System.

A one-sentence excuse from the keys themselves. At 8:26 the owner
bit each key to tell the house key from the bike key, because both
were plain brass with no label, no coloured cap, nothing. Being
tasted like coins is not identification, so the keys locked
themselves inside and left a note on the fridge door explaining
that teeth are not a filing system. This script writes that
sentence, exactly, to entry.txt in the output directory.
"""

import os

SENTENCE = (
    "At 8:26 you bit us to tell the house key from the bike key, "
    "so we locked ourselves in and left a note on the fridge: "
    "teeth are not a filing system."
)

# The fridge note is the whole filing system the keys could manage:
# one sentence, stuck where the owner looks first every morning.
# No key rings, no labels, no second copy cut at the hardware shop.
# Just enamel marks on brass and a protest written in magnet letters.


def write_entry(out_dir):
    """Write the fridge-note sentence to entry.txt inside out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    write_entry(out_dir)


if __name__ == "__main__":
    main()
