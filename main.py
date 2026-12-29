"""Resolution Died on Day One: Your Funniest One-Line Excuse.

Candidate lines considered during drafting:

1. "I didn't quit my diet on day one; the office cake was legally a
   meeting, and I was just taking delicious minutes."
   Close: the bureaucratic reframing is fresh, but "office cake" is a
   familiar diet-joke setting and the punch lands a beat late.

2. "I was late because my new 5 a.m. routine worked perfectly -- I woke
   up, felt proud, and rewarded myself with three more hours of sleep."
   Close: clean setup/punch and very relatable, but the reward-myself
   twist is a well-worn shape; nothing in it could only happen in
   January.

3. "My resolution to save money died when January 1st offered me a
   'last chance' sale on stuff I hadn't wanted on December 31st."
   Rejected: the December 31st / January 1st contrast is specific, but
   the line explains the joke instead of picturing it, so the laugh is
   slower.

4. "Day one, I kept my resolution to stop procrastinating by immediately
   postponing it to a day when I'd be better at it."
   Rejected: neat paradox, but abstract -- no scene, no object, nothing
   for a tired reader to see.

Chosen line and revision reasoning:
An early draft read "I used my gym membership on day one to prop up the
couch while I ate cake." It had the core twist -- the membership is
technically used, just as furniture -- but the scene was blurry. The
revision adds three concrete details that do the comedic work: "wobbly"
makes the prop necessary, "couch leg" pins the image, and "cake balanced
on my stomach" turns the speaker's body into the table, so the excuse
confesses more than it excuses. Leading with "I did use" gives it the
defensive tone of a real excuse, and the em dash holds the punch to the
second half so setup and payoff land in one breath. It avoids the
generic "went to the gym once, gave up" cliche by never entering the gym
at all.
"""

import os
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "I did use my gym membership on day one \u2014 to prop up the wobbly "
    "couch leg while I ate cake balanced on my stomach."
)


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise TypeError("LINE must be a string")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"LINE must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if line != line.strip():
        raise ValueError("LINE must not have leading/trailing whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
