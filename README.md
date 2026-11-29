# Factory sandbox

This repository is a test place for the Gemba factory. Software agents plan, build, review and merge small
changes here, so that the factory can be tested without a change to a real product.

- The work branch is `dev`. Each change goes through a pull request and the merge queue.
- The code is in three small Python files: `words.py`, `letters.py` and `sentences.py`. Their tests are in
  `test_words.py`, `test_letters.py` and `test_sentences.py`.
- Count the words of a file with `python3 words.py <file>`. The command reads the file as UTF-8 text and prints the
  number of words. Words are separated by white space: spaces, tabs and line breaks. Without a file name, the command
  prints how to use it and exits with code 2.

Nothing here is a product. Do not depend on this code.

## Run the tests

From the repository root, run:

```sh
python3 -m unittest -v
```

The same command runs as the `tests` check on each pull request to `dev`.

## Functions

Include an entry for each new public function in the same pull request as its implementation and tests.
Include that entry in each feature plan's scope and acceptance criteria.
Reviewers must compare each new entry with the function and its tests before approval.

- `count_words(text)` returns the number of words separated by white space.
- `longest_word(text)` returns the longest word separated by white space, or `""` if there are no words.
- `shortest_word(text)` returns the shortest word separated by white space, or `""` if there are no words.
- `count_lines(text)` returns the number of non-empty lines. Lines with only spaces or tabs count.
- `average_word_length(text)` returns the mean length of the words separated by white space, or `0.0` if there are
  no words.
- `unique_words(text)` returns a sorted list of the different words in lowercase, separated by white space.
  Punctuation stays part of a word. It returns `[]` if there are no words.
- `word_frequencies(text)` returns a dictionary of the words in lowercase and the number of times each word occurs.
  Words are separated by white space, and punctuation stays part of a word. It returns `{}` if there are no words.
- `count_letters(text)` in `letters.py` returns the number of letters, as Python's `str.isalpha()` defines them.
  Letters outside English count. Digits, white space and punctuation do not count.
- `count_vowels(text)` in `letters.py` returns the number of the letters a, e, i, o and u, in upper or lower case.
  Other letters, such as y or é, do not count.
- `count_consonants(text)` in `letters.py` returns the count of Python `str.isalpha()` letters except a, e, i, o or u,
  in either case. It counts y and letters outside English, such as é. Digits, white space and punctuation do not count.
- `count_sentences(text)` in `sentences.py` returns the number of `.`, `?` and `!` marks. Each mark counts
  separately, so `"..."` counts 3. Text without these marks returns `0`.
