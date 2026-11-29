import unittest

import words


class CountWords(unittest.TestCase):
    def test_counts_the_words_between_white_space(self):
        self.assertEqual(words.count_words("one  two\nthree"), 3)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.count_words(""), 0)


class ShortestWord(unittest.TestCase):
    def test_returns_the_shortest_word(self):
        self.assertEqual(words.shortest_word("ccc a bb"), "a")

    def test_returns_the_first_shortest_word_on_a_tie(self):
        self.assertEqual(words.shortest_word("bb aa ccc"), "bb")

    def test_returns_an_empty_string_when_the_text_has_no_words(self):
        self.assertEqual(words.shortest_word(""), "")
        self.assertEqual(words.shortest_word("  \n "), "")

    def test_splits_words_on_all_white_space(self):
        self.assertEqual(words.shortest_word("three\ntwo  one"), "two")


if __name__ == "__main__":
    unittest.main()
