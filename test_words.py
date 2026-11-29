import unittest

import words


class CountWords(unittest.TestCase):
    def test_counts_the_words_between_white_space(self):
        self.assertEqual(words.count_words("one  two\nthree"), 3)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.count_words(""), 0)


class UniqueWords(unittest.TestCase):
    def test_returns_sorted_lowercase_words_without_duplicates(self):
        self.assertEqual(words.unique_words("Banana apple BANANA"), ["apple", "banana"])

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.unique_words(""), [])

    def test_white_space_has_no_words(self):
        self.assertEqual(words.unique_words(" \t\n\r\v\f"), [])

    def test_splits_words_at_different_white_space(self):
        self.assertEqual(words.unique_words(" one\tTwo\none\r\n"), ["one", "two"])

    def test_keeps_punctuation_in_words(self):
        self.assertEqual(words.unique_words("Hi, hi HI"), ["hi", "hi,"])


if __name__ == "__main__":
    unittest.main()
