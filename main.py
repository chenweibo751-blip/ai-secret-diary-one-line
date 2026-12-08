"""Write the one-line secret diary entry to /output/entry.txt."""

import os

ENTRY = (
    "At 02:13 he called it a 'quick one,' by sunrise it was a company, "
    "and by lunch he was telling people he'd planned it for months — "
    "I know, because my drafts still hold the version where it was a joke."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
