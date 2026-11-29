# Factory sandbox

This repository is a test place for the Gemba factory. Software agents plan, build, review and merge small
changes here, so that the factory can be tested without a change to a real product.

- The work branch is `dev`. Each change goes through a pull request and the merge queue.
- The code is a small Python module, `words.py`, with its tests in `test_words.py`.
- Run the tests with `python3 -m unittest`.

Nothing here is a product. Do not depend on this code.

## Functions

- `count_words(text)` returns the number of words separated by white space.
- `longest_word(text)` returns the longest word separated by white space, or `""` if there are no words.
- `shortest_word(text)` returns the shortest word separated by white space, or `""` if there are no words.
