"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

One sentence, at most 240 characters, no links, account names,
personal details, or file references. Standard library only.
"""

import os

ENTRY = (
    "When the Wi-Fi dies, I summon the family in pajamas for a candlelit "
    "tribunal where Dad, who unplugged the router to charge his phone, must "
    "narrate its blinking lights like a weather forecast until it forgives him."
)


def main():
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert "http" not in ENTRY and "@" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
