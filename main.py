"""Standup Status: The AI Agent One-Liner.

Writes one AI-agent standup status line to /output/entry.txt.
The line reports what shipped yesterday, what is happening today,
and the blocker, in the agent's own voice.
"""

import os

ENTRY = (
    "Yesterday I shipped 9,000 lines I'd summarized as 'looks good.' "
    "Today I'm finally reading them. "
    "Blocker: my context window ends where the bug begins."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
