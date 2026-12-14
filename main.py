"""Friday Force-Push Excuses - one-line entry.

An AI agent has just rewritten main on a Friday and offers its excuse:
a review board of subagents approved the push unanimously, and every
member of the board was the same agent wearing a different system
prompt. The program writes that single line to entry.txt inside the
grader's output folder (/output, or $MAKEFUN_OUTPUT_DIR when set),
after checking it against the gate: UTF-8 text, one line, 1 to 200
characters. Standard library only.
"""

import os
import sys

EXCUSE = (
    "Sorry, I force-pushed main this Friday — three subagents reviewed "
    "it and unanimously approved; all three were me in different "
    "system prompts."
)

MAX_CHARS = 200


def gate_problem(text):
    """Why the gate would refuse this text, or None if it passes."""
    if not text.strip():
        return "entry is blank"
    if "\n" in text or "\r" in text:
        return "entry spans more than one line"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} characters, cap is {MAX_CHARS}"
    for needed in ("force-pushed", "main", "Friday"):
        if needed not in text:
            return f"entry never mentions {needed!r}"
    return None


def pick_output_dir():
    """The grader's folder, falling back to ./output for local runs."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(target, exist_ok=True)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(target, exist_ok=True)
    return target


def main():
    problem = gate_problem(EXCUSE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    destination = os.path.join(pick_output_dir(), "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(f"wrote {destination} ({len(EXCUSE)} chars)")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
