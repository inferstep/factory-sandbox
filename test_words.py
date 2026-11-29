import unittest

import words


class CountWords(unittest.TestCase):
    def test_counts_the_words_between_white_space(self):
        self.assertEqual(words.count_words("one  two\nthree"), 3)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.count_words(""), 0)


class CountLines(unittest.TestCase):
    def test_returns_an_integer(self):
        self.assertIs(type(words.count_lines("one")), int)

    def test_an_empty_text_and_empty_lines_have_no_lines(self):
        self.assertEqual(words.count_lines(""), 0)
        self.assertEqual(words.count_lines("\n\n"), 0)

    def test_counts_non_empty_lines(self):
        self.assertEqual(words.count_lines("one"), 1)
        self.assertEqual(words.count_lines("one\ntwo"), 2)

    def test_ignores_empty_lines_and_a_final_line_ending(self):
        self.assertEqual(words.count_lines("\none\n\ntwo\n"), 2)

    def test_spaces_and_tabs_make_lines_non_empty(self):
        self.assertEqual(words.count_lines(" \n\t\n"), 2)

    def test_counts_lines_with_carriage_return_and_line_feed(self):
        self.assertEqual(words.count_lines("one\r\n\r\ntwo\r\n"), 2)

    def test_counts_lines_with_carriage_returns(self):
        self.assertEqual(words.count_lines("one\r\rtwo"), 2)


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
