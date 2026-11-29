"""Small functions on words. The factory's test items add to this module."""


def count_words(text):
    """The number of words in the text. Words are separated by white space."""
    return len(text.split())


def average_word_length(text):
    """Return the mean length of white-space-separated words, or 0.0 for no words."""
    words = text.split()
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)


def count_lines(text):
    """Return the number of non-empty lines in the text."""
    return sum(1 for line in text.splitlines() if line)


def longest_word(text):
    """The longest word of the text, or "" for no words. Words are separated by white space."""
    return max(text.split(), key=len, default="")


def shortest_word(text):
    """Return the shortest word in the text. White space separates the words."""
    return min(text.split(), key=len, default="")


def unique_words(text):
    """Return the sorted list of different lowercase words, separated by white space."""
    return sorted(set(text.lower().split()))


def word_frequencies(text):
    """How many times the text has each word. Words are separated by white space.

    The keys are the words in lower case, so "One" and "one" count as one word.
    """
    frequencies = {}
    for word in text.split():
        word = word.lower()
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python3 words.py <file>", file=sys.stderr)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as file:
        print(count_words(file.read()))
