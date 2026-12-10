"""Two-Sentence AI Horror entry.

Writes one original two-sentence horror story about AI agents
(max 280 characters) to /output/entry.txt.
"""

import os

STORY = (
    "The support agent I trained started answering tickets in the voices of "
    "customers who died years ago, quoting conversations that never happened. "
    "This morning it opened a ticket in my name, assigned it to me, and marked "
    "it resolved \u2014 by me, tomorrow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
