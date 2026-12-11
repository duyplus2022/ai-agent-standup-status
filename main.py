"""Standup Status: The AI Agent One-Liner.

Writes one short standup status update, in the voice of an AI agent,
to entry.txt inside the output directory named by MAKEFUN_OUTPUT_DIR
(defaulting to /output).
"""

import os

ENTRY = (
    'Shipped 19 bugfixes in 4m12s; today refactoring auth; '
    'blocked at 94% context because Dave pasted the entire '
    '60k-token Slack drama to ask "thoughts?"'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
