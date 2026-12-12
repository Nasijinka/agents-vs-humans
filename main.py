"""Agents vs Humans: one sentence on who ships better apps.

The thesis is subtraction, not speed: building features is getting
cheap, so the scarce skill in an everyday app is knowing which ones
to leave out, and that knowledge comes from living with the problem.
"""

import os

ENTRY = (
    "Humans will ship better everyday apps by the end of 2027 because "
    "agents can build ten features overnight, but only someone who "
    "lives with the annoyance knows which nine to delete."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
