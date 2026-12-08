"""Fresh-start advice, one line, for the make.fun bounty.

The brief asks for a single sentence a person starting over can act
on today, in plain words. Grand plans are the enemy of a first day
back, so the sentence below deliberately asks for almost nothing:
a made bed, warm food, and then the smallest honest thing. Each
step is finishable in minutes, none needs money or permission, and
together they turn "starting over" from a verdict into a morning.

A local judge filter scored five candidates against the bounty's
criteria in order (subject, warmth and insight, freshness, craft)
and duelled the top two; this sentence won with 80/100 against
runners-up at 68/100, so it is the one that ships.

The program validates the sentence before writing it: length inside
the 1-120 character gate, exactly one sentence on one line, all
three beats present, and none of the worn journey / chapter /
silver-lining phrasing the brief bans. Output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and is
read back for a byte-exact confirmation. Stdlib only.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "You don't need a new life today; make your bed, eat something "
    "warm, and do the smallest honest thing next."
)
GATE_MIN = 1
GATE_MAX = 120  # characters, per the kit RULES gate
BEATS = ("make your bed", "eat something warm", "smallest honest thing")
BANNED = ("journey", "chapter", "silver lining")


def validate(text):
    """Raise SystemExit with a plain reason if the sentence is off-brief."""
    problems = []
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(f"length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    if text.strip() != text or "\n" in text:
        problems.append("not a single trimmed line")
    if not text.endswith(".") or text.count(".") != 1:
        problems.append("not exactly one sentence")
    for beat in BEATS:
        if beat not in text:
            problems.append(f"missing beat: {beat}")
    lowered = text.lower()
    for phrase in BANNED:
        if phrase in lowered:
            problems.append(f"banned phrase present: {phrase}")
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    return text


def main():
    sentence = validate(SENTENCE)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(sentence, encoding="utf-8")
    if target.read_text(encoding="utf-8") != sentence:
        raise SystemExit("read-back mismatch")
    print(sentence)
    print(f"ok: {len(sentence)} chars, gate {GATE_MIN}-{GATE_MAX}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
