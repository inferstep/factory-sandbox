# Factory sandbox

This repository is a test place for the Gemba factory. Software agents plan, build, review and merge small
changes here, so that the factory can be tested without a change to a real product.

- The work branch is `dev`. Each change goes through a pull request and the merge queue.
- The code is a small Python module, `words.py`, with its tests in `test_words.py`.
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

- `count_words(text)` returns the number of words separated by white space.
- `longest_word(text)` returns the longest word separated by white space, or `""` if there are no words.
- `shortest_word(text)` returns the shortest word separated by white space, or `""` if there are no words.
- `count_lines(text)` returns the number of non-empty lines. Lines with only spaces or tabs count.
