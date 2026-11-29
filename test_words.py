import unittest

import words


class CountWords(unittest.TestCase):
    def test_counts_the_words_between_white_space(self):
        self.assertEqual(words.count_words("one  two\nthree"), 3)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.count_words(""), 0)


class AverageWordLength(unittest.TestCase):
    def test_multiple_words_have_a_fractional_mean_length(self):
        self.assertEqual(words.average_word_length("a four"), 2.5)

    def test_extra_white_space_does_not_change_the_mean_length(self):
        self.assertEqual(words.average_word_length("  a\t four\n"), 2.5)

    def test_one_word_returns_its_length_as_a_float(self):
        result = words.average_word_length("three")
        self.assertEqual(result, 5.0)
        self.assertIsInstance(result, float)

    def test_empty_or_white_space_only_text_returns_zero_as_a_float(self):
        for text in ("", " \t\n"):
            with self.subTest(text=text):
                result = words.average_word_length(text)
                self.assertEqual(result, 0.0)
                self.assertIsInstance(result, float)


class LongestWord(unittest.TestCase):
    def test_returns_the_longest_word(self):
        self.assertEqual(words.longest_word("a bbb cc"), "bbb")

    def test_returns_the_first_of_two_equally_long_words(self):
        self.assertEqual(words.longest_word("aa bb"), "aa")

    def test_a_text_with_no_words_gives_an_empty_string(self):
        self.assertEqual(words.longest_word(""), "")
        self.assertEqual(words.longest_word("  \n "), "")

    def test_all_kinds_of_white_space_separate_words(self):
        self.assertEqual(words.longest_word("one\nthree  two"), "three")


if __name__ == "__main__":
    unittest.main()
