import unittest

from sentences import count_sentences


class CountSentences(unittest.TestCase):
    def test_each_end_mark_ends_one_sentence(self):
        for text in ("One.", "One?", "One!"):
            with self.subTest(text=text):
                self.assertEqual(count_sentences(text), 1)

    def test_counts_each_sentence(self):
        self.assertEqual(count_sentences("One. Two? Three!"), 3)

    def test_text_without_end_marks_has_no_sentences(self):
        for text in ("", " \t\n", "no end mark"):
            with self.subTest(text=text):
                self.assertEqual(count_sentences(text), 0)

    def test_unfinished_text_at_the_end_is_not_a_sentence(self):
        self.assertEqual(count_sentences("One. unfinished"), 1)

    def test_each_end_mark_counts_even_when_repeated(self):
        self.assertEqual(count_sentences("Wait... Really?!"), 5)
        self.assertEqual(count_sentences(".?!"), 3)

    def test_other_punctuation_and_line_breaks_do_not_end_a_sentence(self):
        self.assertEqual(count_sentences("One, two: three; four\nfive."), 1)

    def test_returns_an_int(self):
        self.assertIsInstance(count_sentences("One."), int)


if __name__ == "__main__":
    unittest.main()
