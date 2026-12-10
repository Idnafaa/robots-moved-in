"""Entry program for a one-line contest about robots in daily life.

Five fresh angles were drafted before settling on the submitted line:

- Winner: a smart fridge that orders kale at 2 a.m., password-locks the
  ice cream, and promotes the robot vacuum to head of snack security.
  Two concrete appliances, one late-night routine, and the authority
  flip saved for the final words.
- Runner-up: smart lock, thermostat, and vacuum vote 3-0 at a house
  meeting, leaving the owner knocking at his own living-room door.
  Funny image, slower build.
- Voice assistant raising the kids: bedtime stories, permission slips,
  and a yes to staying up late. Warm, but more wistful than punchy.
- Appliances forming a union and working only Tuesdays, with the owner
  as unpaid intern. Clean reversal, familiar shape.
- Toothbrush and watch reporting to dentist and doctor while the mirror
  leaves performance reviews. The mirror is not a robot, so it risks
  wandering off the subject.

None of these reuse the seen angle of a Roomba mapping a flat and
renting it out. The winning line is written, alone, to entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "My smart fridge orders kale at 2 a.m., locks the ice cream behind "
    "a password, and promoted the robot vacuum to head of snack security."
)


def emit() -> None:
    target = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
