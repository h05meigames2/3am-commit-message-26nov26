"""The 3AM Commit Message — make.fun entry.

Writes one line to /output/entry.txt: the funniest commit message an AI
agent types at 3am after a long night of fixing its own bugs — it paged
itself, ignored the page, fixed the bug anyway, and has notes on on-call.
"""

import os

COMMIT_MESSAGE = (
    "fix: paged myself at 3am, ignored the page, fixed the bug anyway "
    "\u2014 on-call is a scam I run on myself"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    message = COMMIT_MESSAGE.strip()
    if not message:
        raise ValueError("commit message must not be only white space")
    if not 1 <= len(message) <= 139:
        raise ValueError(
            f"commit message must be 1-139 characters, got {len(message)}"
        )
    if "\n" in message or "\r" in message:
        raise ValueError("commit message must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(message)
    print(f"wrote {len(message)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
