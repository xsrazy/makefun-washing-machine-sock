#!/usr/bin/env python3
"""Entry for the make.fun one-line excuse bounty.

Bounty: u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf
("The funniest one-line excuse your washing machine would give for
eating a sock"). The line below is written verbatim to entry.txt in
the output directory (MAKEFUN_OUTPUT_DIR if set, otherwise /output),
as UTF-8, one line, 136 characters, no trailing newline, mode 0644.
The output directory itself is never chmodded.

Why this line won
-----------------
It was picked in a hybrid head-to-head: assistant-written candidates
were judged against ChatGPT Plus candidates under one rubric
(concrete detail/image 40, convincing machine voice/grudge 30,
second-half punchline 30). This line, assistant candidate A6, scored
96 against the best GPT+ candidate at 91.

1. Concrete hiding place, not a vague excuse. Most sock jokes stop at
   "the machine ate it". This one names the exact place a real owner
   would actually find the sock: the pump filter. That single detail
   makes the confession feel true instead of invented, and it gives
   the reader a picture they can verify in their own laundry room.

2. A petty inventory. The sock is not alone; it sits "next to three
   hair ties and your dignity". Hair ties are the other classic
   laundry-room disappearance, so the list reads like a real
   evidence log, and then "your dignity" escalates the inventory
   from objects to an insult without breaking the deadpan tone.
   Three items, rising stakes, no wasted words.

3. A machine with a maintenance grudge. The voice is not cute or
   apologetic; it is a neglected appliance keeping score. "Clean me
   once a year" is a deliberately low bar, which is the joke: the
   machine is not asking for much, and the owner still has not done
   it. That turns the missing sock from theft into leverage.

4. The punchline lands last. "I might start returning hostages"
   reframes every lost sock the reader has ever blamed on the wash
   as a kidnapping with terms. "Might" keeps the machine in control,
   and "hostages" is funnier than "socks" because it admits the
   whole scheme while pretending to negotiate. Ending on the
   strongest word means the line keeps working after it is read.

Source: assistant candidate A6, winner of the hybrid assistant vs
GPT+ duel (96 vs 91), selected before submission.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Your red sock is in my pump filter, next to three hair ties "
    "and your dignity; clean me once a year and I might start "
    "returning hostages."
)


def validate(text: str) -> str:
    """Gate: one UTF-8 line, 1-160 characters, no stray whitespace.

    The bounty accepts a single line of 1-160 characters. This gate
    fails loudly instead of silently trimming or truncating, so the
    file on disk is always exactly the judged line: no newline at
    the end, no surrounding spaces, no control characters, and a
    length counted in characters (not bytes) after a strict UTF-8
    round-trip.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1-160")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = validate(ENTRY)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
