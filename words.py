"""Small functions on words. The factory's test items add to this module."""


def count_words(text):
    """The number of words in the text. Words are separated by white space."""
    return len(text.split())


def word_frequencies(text):
    """How many times the text has each word. Words are separated by white space.

    The keys are the words in lower case, so "One" and "one" count as one word.
    """
    frequencies = {}
    for word in text.split():
        word = word.lower()
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies
