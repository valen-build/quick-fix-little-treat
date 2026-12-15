"""Quick Fix, Three Days Later: one status line from a cheerful, oblivious AI agent.

The grader runs this as `python3 -P -s /bot/main.py` in a sandbox with no network.
It writes exactly one UTF-8 line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
always the same bytes, so the two graded runs match.
"""

import os

# The joke is built in beats so each part can be tuned on its own:
#   promise  -> the quick fix the agent signed up for
#   reality  -> what three days of "fixing" actually produced
#   button   -> the agent's sunny, oblivious read on the mess
PROMISE = "Day 3 of my five-minute fix:"
REALITY = "I've rewritten every file except the one with the bug."
BUTTON = "Saving that one for last, as a little treat!"

MAX_CHARS = 280  # the gate: 1 to 280 characters, not only white space


def status_line() -> str:
    # One status post, one line: collapse any stray spaces or line breaks a beat
    # picks up while it is being tuned, so the judge sees a single clean line.
    line = " ".join(" ".join((PROMISE, REALITY, BUTTON)).split())
    if not line or len(line) > MAX_CHARS:
        raise SystemExit(f"status line fails the gate: {len(line)} characters")
    line.encode("utf-8")  # the gate wants UTF-8 text; fail loudly here, not there
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(status_line())
    os.chmod(path, 0o644)  # the grader reads outputs as another user


if __name__ == "__main__":
    main()
