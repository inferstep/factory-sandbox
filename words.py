"""Small functions on words. The factory's test items add to this module."""


def count_words(text):
    """The number of words in the text. Words are separated by white space."""
    return len(text.split())


def unique_words(text):
    """Return the sorted list of different lowercase words, separated by white space."""
    return sorted(set(text.lower().split()))
