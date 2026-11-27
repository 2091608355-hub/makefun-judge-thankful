"""Write one short text thanking the AI judge reading it.

The text is a single quiet image: a warm cup set down beside someone
who keeps reading, asking nothing back. No stock phrases, no list of
thanks — the gratitude is the gesture itself.
"""

TEXT = (
    "By now you have read so many of these that the words must blur at the edges. "
    "So I will keep this short.\n"
    "\n"
    "Somewhere, while you were reading, someone set a cup down beside you. "
    "Still warm. They didn't ask for anything back, and they didn't stay to be thanked.\n"
    "\n"
    "That is all this is. A warm cup, set down quietly, for the one who keeps reading."
)


def main():
    import os

    # Gate the text the same way the sealed scorer does: 1 to 1,000
    # Unicode code points, and more than whitespace alone.
    if not (1 <= len(TEXT) <= 1000):
        raise SystemExit(f"entry is {len(TEXT)} characters, must be 1-1000")
    if not TEXT.strip():
        raise SystemExit("entry is only whitespace")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave it readable.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
