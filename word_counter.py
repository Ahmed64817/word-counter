#!/usr/bin/env python3
"""Count lines, words and characters in a text file.

Usage:
    python word_counter.py FILE
    python word_counter.py FILE --top 5
"""

import argparse
import collections
import sys


def read_text(path):
    """Return the whole file as one string."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"File not found: {path}")
        sys.exit(1)
    except UnicodeDecodeError:
        print(f"{path} does not look like a text file.")
        sys.exit(1)


def count_lines(text):
    if text == "":
        return 0
    return len(text.splitlines())


def count_words(text):
    return len(text.split())


def count_characters(text):
    return len(text)


def most_common_words(text, top):
    """Return the top N words as (word, count) pairs, ignoring punctuation."""
    words = [word.strip(".,!?;:\"'()[]").lower() for word in text.split()]
    words = [word for word in words if word]
    return collections.Counter(words).most_common(top)


def main():
    parser = argparse.ArgumentParser(
        description="Count lines, words and characters in a text file."
    )
    parser.add_argument("path", help="path to the text file")
    parser.add_argument(
        "--top", type=int, default=0, help="also show the N most common words"
    )
    args = parser.parse_args()

    text = read_text(args.path)

    print(f"File:       {args.path}")
    print(f"Lines:      {count_lines(text)}")
    print(f"Words:      {count_words(text)}")
    print(f"Characters: {count_characters(text)}")

    if args.top > 0:
        print(f"\nTop {args.top} words:")
        for word, count in most_common_words(text, args.top):
            print(f"  {word:<15} {count}")


if __name__ == "__main__":
    main()
