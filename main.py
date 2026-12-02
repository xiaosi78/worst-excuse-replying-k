"""worst-excuse-replying-k: writes the entry line to /output/entry.txt."""

import os

ENTRY = "I read your three paragraphs to my accountant. He charged me $180 for the hour and wrote my feelings off as a business expense. I replied 'k' because the feelings were already deducted."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(
            f"entry line must be 1-280 characters, got {len(ENTRY)}"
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
