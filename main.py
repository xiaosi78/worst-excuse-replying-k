"""worst-excuse-replying-k: writes the entry line to /output/entry.txt.

The entry is a single deadpan reply to a long, over-explained message:
the feelings were already deducted, so there was nothing left to say."""

import os

MIN_LEN = 1
MAX_LEN = 280

ENTRY = "I read your three paragraphs to my accountant. He charged me $180 for the hour and wrote my feelings off as a business expense. I replied 'k' because the feelings were already deducted."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not MIN_LEN <= len(ENTRY) <= MAX_LEN:
        raise ValueError(
            f"entry line must be {MIN_LEN}-{MAX_LEN} characters, got {len(ENTRY)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        read_back = f.read()
    if read_back != data:
        raise ValueError("verification failed: /output/entry.txt does not match the entry line")


if __name__ == "__main__":
    main()
