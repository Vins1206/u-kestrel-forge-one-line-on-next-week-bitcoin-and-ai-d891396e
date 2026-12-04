"""One Line on Next Week: Bitcoin and AI Agents.

Deterministic entry: writes a single bold, funny prediction about
Bitcoin and AI agents next week to /output/entry.txt.
"""

import os

LINE = "Next week Bitcoin crashes the moment AI agents discover leverage, buy the top, and write a 40-page postmortem blaming their training data."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only whitespace, and a single sentence.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
