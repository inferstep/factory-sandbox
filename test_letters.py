import unittest

import letters


class CountLetters(unittest.TestCase):
    def test_counts_the_letters(self):
        self.assertEqual(letters.count_letters("Hello, World!"), 10)

    def test_digits_are_not_counted(self):
        self.assertEqual(letters.count_letters("abc 123"), 3)

    def test_white_space_and_punctuation_are_not_counted(self):
        self.assertEqual(letters.count_letters(" \t\n.,!?-123"), 0)

    def test_an_empty_text_has_no_letters(self):
        self.assertEqual(letters.count_letters(""), 0)

    def test_non_english_letters_are_counted(self):
        self.assertEqual(letters.count_letters("café"), 4)

    def test_the_result_is_an_int(self):
        self.assertIsInstance(letters.count_letters("abc"), int)


class CountVowels(unittest.TestCase):
    def test_counts_the_vowels_in_a_mixed_text(self):
        self.assertEqual(letters.count_vowels("Hello, World!"), 3)

    def test_upper_case_vowels_are_counted(self):
        self.assertEqual(letters.count_vowels("AEIOU aeiou"), 10)

    def test_an_empty_text_has_no_vowels(self):
        self.assertEqual(letters.count_vowels(""), 0)

    def test_a_text_without_vowels_returns_0(self):
        self.assertEqual(letters.count_vowels("rhythm"), 0)

    def test_y_and_accented_letters_are_not_counted(self):
        self.assertEqual(letters.count_vowels("yé"), 0)

    def test_the_result_is_an_int(self):
        self.assertIsInstance(letters.count_vowels("abc"), int)


class CountConsonants(unittest.TestCase):
    def test_counts_the_consonants(self):
        self.assertEqual(letters.count_consonants("Hello, World!"), 7)

    def test_upper_and_lower_case_consonants_are_counted(self):
        self.assertEqual(letters.count_consonants("bcDFyY"), 6)

    def test_vowels_are_not_counted(self):
        self.assertEqual(letters.count_consonants("aeiouAEIOU"), 0)

    def test_an_empty_text_has_no_consonants(self):
        self.assertEqual(letters.count_consonants(""), 0)

    def test_digits_white_space_and_punctuation_are_not_counted(self):
        self.assertEqual(letters.count_consonants(" \t\n.,!?-123"), 0)

    def test_non_english_letters_are_counted(self):
        self.assertEqual(letters.count_consonants("éÉβ"), 3)

    def test_the_result_is_an_int(self):
        self.assertIsInstance(letters.count_consonants("abc"), int)


if __name__ == "__main__":
    unittest.main()
