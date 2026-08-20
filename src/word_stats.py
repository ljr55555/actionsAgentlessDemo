"""Count word frequencies in a text file and report the top N words."""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

WORD_RE = re.compile(r"[A-Za-z']+")


def count_words(text: str) -> Counter:
    """Return a Counter of lowercased word frequencies found in text."""
    words = WORD_RE.findall(text.lower())
    return Counter(words)


def top_words(text: str, n: int = 10) -> list[tuple[str, int]]:
    """Return the n most common (word, count) pairs in text."""
    return count_words(text).most_common(n)


def format_report(pairs: list[tuple[str, int]]) -> str:
    """Render (word, count) pairs as an aligned text report."""
    if not pairs:
        return "No words found."
    width = max(len(word) for word, _ in pairs)
    return "\n".join(f"{word:<{width}}  {count}" for word, count in pairs)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Path to a text file")
    parser.add_argument("-n", "--top", type=int, default=10, help="Number of top words to show")
    args = parser.parse_args(argv)

    if not args.path.is_file():
        print(f"error: file not found: {args.path}", file=sys.stderr)
        return 1

    text = args.path.read_text(encoding="utf-8")
    print(format_report(top_words(text, args.top)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
