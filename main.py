"""Funniest CAPTCHA One-Liner — make.fun entry.

One line a CAPTCHA challenge says to a human proving they are not a robot,
in the machine's own voice: fake politeness, suspicion, and its tiny bit of
power. The program validates the line and writes it to /output/entry.txt.
"""

import os
import sys

LINE = (
    "Congratulations, you passed! ...Just kidding -- that was only the "
    "practice round. The real test starts now, and I decide when it ends."
)

MAX_CHARS = 200

# Words that mark the line as the machine speaking to the human in front of
# it, rather than a joke about robots told by a bystander.
MACHINE_VOICE_WORDS = ("I ", "you", "your")


def check_length(line):
    """The gate wants 1 to 200 UTF-8 characters of non-blank text."""
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )


def check_single_line(line):
    """Exactly one line: no line breaks, no leading/trailing whitespace,
    no doubled spaces left over from an edit."""
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if "  " in line:
        raise ValueError("line must not contain doubled spaces")


def check_captcha_voice(line):
    """The joke must come from the CAPTCHA itself talking to the human:
    it addresses the human and speaks in the first person."""
    lowered = line.lower()
    if "you" not in lowered:
        raise ValueError("line must address the human ('you')")
    if not any(word.lower() in lowered for word in MACHINE_VOICE_WORDS):
        raise ValueError("line must sound like the machine speaking")


def validate(line):
    """Run every check; raise ValueError on the first problem found."""
    check_length(line)
    check_single_line(line)
    check_captcha_voice(line)
    return True


def main():
    try:
        validate(LINE)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print("characters: %d" % len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
