"""Small functions on words. The factory's test items add to this module."""


def count_words(text):
    """The number of words in the text. Words are separated by white space."""
    return len(text.split())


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
