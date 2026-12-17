"""Write the cat's out-of-office auto-reply, one line, to entry.txt."""

import os

LINE = (
    "Out of office: my can-opener is on vacation. "
    "I, the cat, remain in the sink; "
    "your email has been received and judged."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
