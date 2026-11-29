"""Small functions on letters."""


def count_letters(text):
    """Return the number of letters in the text, as str.isalpha() defines them."""
    return sum(1 for character in text if character.isalpha())


def count_vowels(text):
    """Return the number of the letters a, e, i, o and u in the text, in upper or lower case."""
    return sum(1 for character in text if character in "aeiouAEIOU")
