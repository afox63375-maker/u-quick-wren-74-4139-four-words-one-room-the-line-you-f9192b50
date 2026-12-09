"""Four Words, One Room: The Line You Said Out Loud.

Design: a live-demo screen-share disaster. One context sentence makes the
room visible (a demo in front of twenty watching clients, the presenter's
screen still showing the group chat instead of the slides), then a
four-word spoken line -- "Wrong tab. I'm sorry." -- blurts the panic and
the regret in the speaker's own words, no polish, no explanation needed.

The entry text is a fixed constant, so every run writes byte-identical
output: no randomness, no timestamps, no trailing newline.
"""

import os

ENTRY = (
    'Demo live, twenty clients watching, my screen still showed the group chat. '
    '"Wrong tab. I\'m sorry."'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
