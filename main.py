"""Entry program: writes one excuse line to /output/entry.txt.

The joke: a spider has taken up residence in the speaker's jeans, and
the two of them have negotiated terms. Until the tenant moves out and
settles the rent, the pajamas stay on. It is an excuse with a landlord
problem, which makes it oddly respectable.
"""

import os

LINE = (
    "I found a spider in my jeans, and we agreed I'd keep the pajamas "
    "until he moved out and paid rent."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
