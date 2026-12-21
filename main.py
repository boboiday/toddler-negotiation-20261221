"""Toddler's One-Line Negotiation: writes one bargaining line to /output/entry.txt."""

from pathlib import Path

LINE = "You said just one more book, so I taped all four together with your tape, and now it's only one."

OUTPUT_FILE = Path("/output/entry.txt")
STORYTIME_CEILING = 120


def main() -> None:
    if "\n" in LINE or len(LINE) > STORYTIME_CEILING:
        raise SystemExit("bedtime bargain broke the rules: keep it to one short breath")
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
