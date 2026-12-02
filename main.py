"""Sell Sunscreen to a Vampire (make.fun).

Writes the single entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), exactly as the judge reads it.

Judge gate (see bounty rules / kit):
  * exactly ONE line -- no embedded newline, no trailing newline;
  * 1-199 characters, UTF-8, not whitespace-only;
  * the line must sell sunscreen to a vampire, with both the sunscreen
    and the vampire unmistakable in it.

The line: a vampire who spent 400 years dodging daylight like a bill
collector finally buys one tube of SPF 50 -- and is doing brunch in July.
The twist is mundane, not mythic: no coffin, no mirror, no garlic, no
stake. Daylight is reframed as an annoying creditor, and the payoff is
the most ordinary daytime pleasure there is (brunch), which is exactly
what the sunscreen buys him.

Pure standard library only; deterministic -- the same line every run.
"""

import os
import sys

# The entry line, in two beats so the wording stays editable in one place.
# Beat 1 (the problem): 400 years of dodging daylight, framed as dodging
# a bill collector -- a modern, mundane dread instead of a gothic one.
# Beat 2 (the payoff): one tube of SPF 50 sunscreen, and the vampire is
# doing brunch in July -- the purchase, and the daylight life it unlocks.
_BEAT_PROBLEM = "I'm a vampire: 400 years dodging daylight like a bill collector"
_BEAT_PAYOFF = "One tube of SPF 50 sunscreen, and I'm doing brunch in July"

MIN_LENGTH = 1
MAX_LENGTH = 199
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_line() -> str:
    """Assemble the single entry line from its two beats."""
    return "{problem}. {payoff}.".format(
        problem=_BEAT_PROBLEM, payoff=_BEAT_PAYOFF
    )


def validate(line: str) -> None:
    """Enforce the judge's gate; raise ValueError on any violation."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline)")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be {0}-{1} characters, got {2}".format(
                MIN_LENGTH, MAX_LENGTH, len(line)
            )
        )
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if "vampire" not in line.lower():
        raise ValueError("entry must name the vampire")
    if "sunscreen" not in line.lower() and "spf" not in line.lower():
        raise ValueError("entry must name the sunscreen")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")


def main() -> int:
    line = build_line()
    try:
        validate(line)
    except ValueError as exc:
        print("invalid entry: {0}".format(exc), file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
