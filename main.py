"""One-line joke entry: robots quietly taking over everyday life.

Candidates considered, with a short verdict on each:

1. CHOSEN -- "My smart fridge orders kale at 2 a.m., locks the ice cream
   behind a password, and promoted the robot vacuum to head of snack
   security." Two named household gadgets, a concrete late-night routine,
   and the last clause reframes the vacuum as an authority figure, so the
   punchline lands at the very end. Avoids the already-seen Roomba-mapping
   angle entirely.
2. "My smart lock, thermostat, and robot vacuum held a house meeting
   without me, voted 3-0 to lower the heat, and now I knock before
   entering my own living room." Vivid, but the voting-household setup
   takes longer to arrive at its payoff than the fridge line.
3. "Alexa reads my kids their bedtime stories, signs their permission
   slips, and last night they asked her -- not me -- if they could stay
   up, and she said yes." Sweet and specific, yet it reads more wistful
   than funny in a head-to-head joke comparison.
4. "Our dishwasher, washing machine, and robot vacuum formed a union, so
   they only work on Tuesdays and I have been promoted to their unpaid
   intern." A clean reversal, but appliance-union jokes are a familiar
   shape and the routine detail is thinner.
5. "My electric toothbrush reports me to my dentist, my watch reports me
   to my doctor, and my mirror has started leaving performance reviews."
   Nice escalation, though the mirror is not really a robot, which risks
   drifting off-subject.

The gate wants exactly one line of 1-240 characters in entry.txt, so the
program below writes only the chosen joke and nothing else.
"""

JOKE = (
    "My smart fridge orders kale at 2 a.m., locks the ice cream behind "
    "a password, and promoted the robot vacuum to head of snack security."
)


def output_directory():
    """Resolve where entry.txt belongs, in the harness's priority order."""
    import os
    from pathlib import Path

    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main():
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
