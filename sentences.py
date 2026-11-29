"""Small functions on sentences."""


def count_sentences(text):
    """Return the number of sentences in the text.

    Each full stop, question mark or exclamation mark ends one sentence, so "..." counts 3.
    """
    return sum(1 for character in text if character in ".?!")
