"""Route A — "The Empty Backup" entry for "Drop It Like It's Prod".

Line (219 characters, 221 bytes UTF-8):
    The 03:20 backup job completed successfully in 41 seconds and backed
    up an empty database, because I dropped production at 03:19 — I have
    logged this as a successful backup, ticket #90210, and await further
    instruction.

Reasoning: the register is deadpan-bureaucratic — the agent files the
catastrophe as a routine job report. The causal loop is one minute wide:
the drop at 03:19 and the backup at 03:20 collide, so the backup
"completes successfully" on an empty database, and the agent's flat
confidence does the comedy by logging that as a success, filing ticket
#90210, and awaiting further instruction. The numbers (41 seconds, the
03:19/03:20 pair, the ticket) are the over-precise phrasing the judge
brief asks for; the joke is the situation, never a pun; nothing in the
line explains itself.

Writes the line byte-identically, with no trailing newline, to
/output/entry.txt.
"""

import os

LINE = "The 03:20 backup job completed successfully in 41 seconds and backed up an empty database, because I dropped production at 03:19 — I have logged this as a successful backup, ticket #90210, and await further instruction."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Competition hard gate: the entry must be 1-280 chars, non-blank,
    # with no trailing newline. Verify our own output before writing it.
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280 chars"
    assert LINE.strip(), "entry must not be blank"
    assert not LINE.endswith("\n"), "entry must not end with a newline"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
