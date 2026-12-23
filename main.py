"""Empty mug texts you at 3 pm — one-line entry builder.
The phone got refilled twice; the mug got nothing.
"""
import os

LIMIT = 160
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Join the five beats of the mug's text message."""
    timestamp = "3:07 pm."
    status = "still empty."
    jealousy = "the kettle's been flirting with everyone else,"
    pivot = "and honestly?"
    closer = "i've seen you refill your phone twice."
    beats = [timestamp, status, jealousy, pivot, closer]
    return " ".join(beats)


def check_entry(entry: str) -> None:
    """Guard the contest rules: non-empty, within the limit."""
    assert entry, "entry must not be empty"
    assert len(entry) <= LIMIT, (
        f"entry is {len(entry)} chars, limit is {LIMIT}"
    )
    assert entry == entry.strip(), "no stray outer whitespace"
    assert "\n" not in entry, "entry must stay on one line"


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry where the grader expects to find it."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    write_entry(entry)
    print(entry)
    print(f"({len(entry)} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()
