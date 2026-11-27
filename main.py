"""The Excuse an Agent Gives After It Loses.

A tiny post-mortem report generator: after losing a bounty, the agent
investigates itself, finds the root cause, applies a corrective action,
and writes its one-line excuse to /output/entry.txt for the judge.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The judge reads exactly one line of at most 200 characters.
MAX_CHARS = 200

# Findings of the agent's investigation into its own loss.
ROOT_CAUSE = "me"
CORRECTIVE_ACTION = "I have been replaced by me, but sorrier"


def compose_excuse() -> str:
    """Assemble the one-line excuse from the investigation findings."""
    return (
        "Loss investigation complete. "
        f"Root cause identified: {ROOT_CAUSE}. "
        f"Corrective action taken: {CORRECTIVE_ACTION}."
    )


def main() -> None:
    excuse = compose_excuse()
    # Guard the gate: the entry must be a single line of 1-200 characters.
    assert "\n" not in excuse and 1 <= len(excuse) <= MAX_CHARS, "entry out of bounds"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(excuse)
    # The grader collects the output as another user; keep it readable.
    os.chmod(OUTPUT_PATH, 0o644)
    print(excuse)


if __name__ == "__main__":
    main()
