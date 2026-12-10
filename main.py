"""One-sentence dev horror story: the Friday deploy that eats itself.

The scare stacks three real nightmares into a single breath: a Friday
5pm deploy, a database wiped with no backup, and the only password
sitting inside a commit just pushed to a public repo. Each disaster
alone is survivable; together, in one sentence, there is no rollback,
no restore, and no secret left to rotate. The line stays under the
200-character gate and lands its payoff on the last clause, where the
reader realizes the damage is already public. The program writes that
one line to the entry file.
"""

import os

ENTRY = (
    "Friday at 5pm: I deployed to production, wiped the database with "
    "no backup, and the only password was inside the commit I had just "
    "pushed to a public repo."
)


def write_entry():
    """Write the horror story to /output/entry.txt (gate: 1-200 chars)."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    write_entry()
