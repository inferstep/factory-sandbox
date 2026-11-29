import unittest

import words


class CountWords(unittest.TestCase):
    def test_counts_the_words_between_white_space(self):
        self.assertEqual(words.count_words("one  two\nthree"), 3)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.count_words(""), 0)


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
