"""Entry program for the wallet-the-day-after-payday bounty.

The judged text is a single line spoken by the wallet itself.
Running this file stores that line where the grader expects it.
"""

import os

LINE = (
    "Yesterday I was fat with your salary; today I'm guarding $3.17, "
    "a bus token, and the receipt for the $38 'emergency' sushi you "
    "ordered right after paying $900 rent like a hero."
)

TARGET = "/output/entry.txt"
# Local runs without a writable /output land beside the program instead.
FALLBACK = "entry.txt"


def save(text: str) -> str:
    """Persist *text*, preferring the grader directory."""
    folder = os.path.dirname(TARGET)
    try:
        os.makedirs(folder, exist_ok=True)
        with open(TARGET, "w", encoding="utf-8") as handle:
            handle.write(text)
        return TARGET
    except OSError:
        with open(FALLBACK, "w", encoding="utf-8") as handle:
            handle.write(text)
        return FALLBACK


if __name__ == "__main__":
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line is outside the 1-200 character gate")
    save(LINE)
