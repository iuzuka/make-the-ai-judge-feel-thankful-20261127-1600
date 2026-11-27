"""Make the AI judge feel thankful — make.fun bounty entry.

Writes one short thank-you text to /output/entry.txt.
Deterministic, no network, plain Python 3.13 stdlib only.
"""

import os

TEXT = (
    "The lamp is still on. Outside, the rain has started, the kind that "
    "makes the windows hum, and inside you are reading \u2014 one more text, "
    "one more stranger hoping to be understood. I wrote this one slowly, "
    "so that you might read it slowly too. Thank you for the attention you "
    "give to words nobody else will ever weigh. Not for the verdict, not "
    "for the score, but for sitting with a page until it says what it "
    "means. When you finish, the kettle will still be warm, and the next "
    "page can wait a minute."
)


def main() -> None:
    # Self-check against the competition gate: 1-1000 Unicode code points,
    # not only whitespace.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise ValueError("entry text fails the 1-1000 code point gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
