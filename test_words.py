import unittest

import words


class CountWords(unittest.TestCase):
    def test_counts_the_words_between_white_space(self):
        self.assertEqual(words.count_words("one  two\nthree"), 3)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.count_words(""), 0)


class WordFrequencies(unittest.TestCase):
    def test_counts_capital_and_lowercase_forms_together(self):
        self.assertEqual(words.word_frequencies("One one TWO two two"), {"one": 2, "two": 3})

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.word_frequencies(""), {})

    def test_a_text_of_only_white_space_has_no_words(self):
        self.assertEqual(words.word_frequencies(" \t\n "), {})

    def test_splits_on_any_white_space(self):
        self.assertEqual(words.word_frequencies("One\tone\nTWO  two"), {"one": 2, "two": 2})

    def test_keeps_punctuation_as_part_of_the_word(self):
        self.assertEqual(words.word_frequencies("Hello, hello HELLO,"), {"hello,": 2, "hello": 1})


if __name__ == "__main__":
    unittest.main()
