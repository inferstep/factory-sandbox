"""Small functions on words. The factory's test items add to this module."""


def count_words(text):
    """The number of words in the text. Words are separated by white space."""
    return len(text.split())


def shortest_word(text):
    """Return the shortest word in the text. White space separates the words."""
    return min(text.split(), key=len, default="")
