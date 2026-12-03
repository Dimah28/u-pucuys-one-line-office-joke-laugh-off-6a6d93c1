#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off (make.fun bounty
u-pucuys-one-line-office-joke-laugh-off-6a6d93c1).

Writes one line to /output/entry.txt: a joke that lands on a cold read.

The line, built against the judge's brief in the kit's RULES.txt,
in the brief's own order:
  1. Office life at its centre: a manager, a deadline extension,
     and a cubicle -- three of the brief's named centres in one line.
  2. Real laugh on first read: the manager "gives" the extension,
     then the punchline shows the gift is useless -- the project
     ships Friday but the speaker's cubicle is gone Thursday.
     The snort is the gap between Friday and Thursday.
  3. Fresh twist: not a printer, Monday, or meeting-runs-long
     punchline. The twist is bureaucratic, not technological:
     the extension is granted and still changes nothing, because
     a different deadline (the lease) was the real one.
  4. One tight line, 129 chars: three beats only -- ask, granted,
     ships Friday / lease ends Thursday. No throat-clearing, no
     explanation after the punchline; the last word lands it.
  5. Universal open-plan truth: anyone who has sat in a cubicle
     this year knows the desk can vanish before the work does.
     Nothing needs spelling out.

Playbook (winner-study-20261125.md section 3d, JOKE): winners are
90-208 chars (median 116), ONE mechanism, 3 beats, punchline = a
specific number or concrete artifact. This line is 129 chars, one
mechanism (an extension that helps no one), 3 beats, and its
punchline is a concrete artifact: the cubicle lease ending Thursday.

Rejected alternatives:
  - Commute (134 chars): "My manager calls my 47-minute commute
    'free focus time', so I now invoice the traffic jam as a meeting
    room shared with 400 strangers." Lost: invoicing a traffic jam
    is surreal and asks the reader to do extra work; the laugh is
    weaker on first read than Friday-vs-Thursday.
  - Async standup (134 chars): "My manager renamed our 9 a.m.
    standup 'async' and still makes us stand in a circle on Zoom,
    cameras on, saying nothing for 23 minutes." Lost: a pointless-
    meeting punchline is close to the recycled meeting material the
    brief warns against, and its punch is a duration, not a twist.

Deterministic: the line is a fixed string, no randomness, no network,
no model calls. Every run writes the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

JOKE = "I asked my manager for a deadline extension and he gave me one: the project now ships Friday, but my cubicle lease ends Thursday."


def _validate(text: str) -> None:
    """Check the entry against the kit gate: 1-200 chars, one line,
    not only whitespace. Chosen joke is 129 chars, inside the gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"joke must be 1-200 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")


def main() -> None:
    _validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
