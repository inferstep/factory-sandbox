"""Small functions on words. The factory's test items add to this module."""


def count_words(text):
    """The number of words in the text. Words are separated by white space."""
    return len(text.split())


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python3 words.py <file>", file=sys.stderr)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as file:
        print(count_words(file.read()))
