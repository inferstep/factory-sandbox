"""Small functions on letters."""


def count_letters(text):
    """Return the number of letters in the text, as str.isalpha() defines them."""
    return sum(1 for character in text if character.isalpha())
