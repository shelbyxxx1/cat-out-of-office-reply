"""Write the cat's out-of-office auto-reply, one line, to entry.txt.

The owner is on vacation; the cat, unimpressed, has set the auto-reply
from the sink. The grader mounts the repository read-only and does not
set MAKEFUN_OUTPUT_DIR, so the output defaults to /output.
"""

import os

# One line, 117 characters: the vacation is explicit, the owner is named
# the way a cat sees them, and the corporate receipt is paid off by the
# final word.
LINE = (
    "Out of office: my can-opener is on vacation. "
    "I, the cat, remain in the sink; "
    "your email has been received and judged."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
