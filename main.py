"""Write the cold-email subject formula to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [specific result] for [their team], without [their pain]\n"
    "Example: 11 extra demos for Acme's SDRs, without new headcount"
)


def main() -> None:
    assert 1 <= len(ENTRY.split()) < 40, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
