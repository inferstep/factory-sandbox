import os
import subprocess
import sys
import tempfile
import unittest

import words

WORDS_PY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.py")


class CountWords(unittest.TestCase):
    def test_counts_the_words_between_white_space(self):
        self.assertEqual(words.count_words("one  two\nthree"), 3)

    def test_an_empty_text_has_no_words(self):
        self.assertEqual(words.count_words(""), 0)


class WordsCommand(unittest.TestCase):
    def test_prints_the_word_count_of_a_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "text.txt")
            with open(path, "w", encoding="utf-8") as file:
                file.write("one  two\nthree\tfour")
            result = subprocess.run([sys.executable, WORDS_PY, path], capture_output=True, text=True)
        self.assertEqual(result.stdout, "4\n")
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.returncode, 0)

    def test_prints_zero_for_an_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "empty.txt")
            open(path, "w", encoding="utf-8").close()
            result = subprocess.run([sys.executable, WORDS_PY, path], capture_output=True, text=True)
        self.assertEqual(result.stdout, "0\n")
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.returncode, 0)

    def test_prints_the_usage_without_a_file_name(self):
        result = subprocess.run([sys.executable, WORDS_PY], capture_output=True, text=True)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "Usage: python3 words.py <file>\n")
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
