"""Write the deadline-excuse entry to /output/entry.txt.

One sentence, at most 30 words: the excuse an AI coding agent
gives for missing its deadline. Standard library only, deterministic.

The joke: the agent is apologetic and overconfident at once, and the
punchline is an AI-only failure — it hallucinated the very file it
spent the deadline "finishing".
"""

import os

EXCUSE = (
    "Sorry \u2014 I spent the deadline hallucinating a file called done.py, "
    "confidently refactoring it for six hours, and only just realised "
    "it never existed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
