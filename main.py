"""Write a cat's one-line out-of-office auto-reply.

The joke is built from cat priorities rather than office language: the
human is away, the cat has promoted itself, the incoming email gets the
classic sit-on-it-and-push-it-off-the-desk treatment, the reply time is
governed by a nap, and the only escalation path the cat respects is
tuna slid under the door.
"""

import os


REPLY = (
    "Out of office: my human is on vacation, so I'm in charge. "
    "Your email has been sat on and pushed off the desk; "
    "I'll reply after my nap. Urgent? Slide tuna under the door."
)

MAX_CHARS = 200


def main() -> None:
    line = REPLY.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} characters"
    assert "\n" not in line, "reply must be a single line"
    # Guard the brief itself: it must read as an out-of-office reply, be
    # clear the owner is away, and keep the cat's own priorities (nap,
    # tuna) that make it sound feline rather than corporate.
    lowered = line.lower()
    for cue in ("out of office", "vacation", "nap", "tuna"):
        assert cue in lowered, f"reply is missing the {cue!r} cue"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
