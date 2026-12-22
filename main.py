"""A tiny excuse-delivery machine, built around one stubborn tenant.

Picture the scene: morning, closet open, jeans waiting. Except the
jeans already have an occupant — eight legs, zero shame, and what
looks suspiciously like a lease agreement. Rather than evicting the
little squatter by force, our hero chose diplomacy: the pajamas stay
on until the spider vacates the denim and coughs up back rent.

That is the whole gag. One line, no props, no setup beyond a pair of
trousers turned into rental property. The humour lands because the
excuse is delivered like a perfectly reasonable housing dispute,
complete with a tenant who owes money and a landlord who would
rather stay in sleepwear than argue about it before coffee.

This script simply guards that line, checks it obeys the contest
limits, and drops it into the output file where the judges can
collect it. Nothing fancy — the spider handles the comedy, the
code just makes sure he gets his paperwork filed on time.
"""

import os

LINE = (
    "I found a spider in my jeans, and we agreed I'd keep the pajamas "
    "until he moved out and paid rent."
)


def main() -> None:
    # First, the bouncer checks: the excuse must fit the length cap
    # and stay on a single line, exactly as the brief demands.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    # Make sure the drop-off folder exists before filing anything,
    # so a missing directory never ruins the spider's big moment.
    os.makedirs("/output", exist_ok=True)
    # Write the line plus a trailing newline, neat as a rent receipt.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Echo the result for whoever is watching the terminal, along
    # with the character count as a quick sanity check.
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
