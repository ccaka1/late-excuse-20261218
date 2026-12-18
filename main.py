#!/usr/bin/env python3
"""Late: one send-ready excuse for being late to work.

Entry for make.fun's "One Line: The Funniest Excuse for Being
Late to Work". The kit's sealed gate accepts UTF-8 text of 1 to
500 characters at /output/entry.txt, and its published judge
brief asks for copy that reads as a real App Store description:
what the app does first, the core benefit in the first sentence,
concrete features, a scannable flow, and a closing invitation to
download. So the entry is the store listing for "Late", an app
that writes the excuse, with the funniest line it produces quoted
inside it. Standard library only and deterministic.

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

MAX_CHARS = 500

# First sentence: the app and its benefit, before the boss can
# finish asking where you are. Then how it works in one breath
# (who is waiting, how late, how honest), the sample excuse as
# proof of voice, three concrete features a shopper can scan,
# and a closing line that invites the download.
TEXT = """\
Late turns a bad morning into one send-ready excuse before your boss finishes typing "where are you?" Pick who is waiting, how late you are, and how honest you feel; get a line that sounds human: "Sorry - my alarm did go off; I negotiated with it like a hostage situation, and it won."
- Tuned for bosses, meetings and Monday standups
- Remembers excuses, so traffic never repeats in one week
- One tap to copy, send and walk in calm
Download Late, and arrive with a story worth the wait.
"""


def check_gate(text: str) -> None:
    """Fail loudly if the text breaks the sealed gate or the brief."""
    assert 1 <= len(text) <= MAX_CHARS, f"text is {len(text)} characters"
    assert text.strip(), "text is blank"
    assert text.isascii(), "plain ASCII keeps bytes equal to characters"
    assert len(text.encode("utf-8")) == len(text)
    # The judge's brief, checked in its own order: a store listing
    # that opens with what the app does, a benefit up front, a
    # concrete feature list, and a download invitation to close.
    assert text.startswith("Late turns a bad morning into")
    assert "send-ready excuse" in text.split(".")[0]
    assert text.count("\n- ") == 3, "expected a three-item feature list"
    assert text.rstrip().endswith("arrive with a story worth the wait.")
    assert "Download Late" in text
    # The sponsor's own cap: the excuse itself, quoted in the
    # listing, must stand alone as one line of at most 160
    # characters, so it can be copied and sent as it is.
    excuse = text.split('sounds human: "', 1)[1].split('"', 1)[0]
    assert "\n" not in excuse, "the excuse must be one line"
    assert len(excuse) <= 160, f"excuse is {len(excuse)} characters"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    check_gate(TEXT)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {target} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
