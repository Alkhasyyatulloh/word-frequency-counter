# word-frequency-counter

Count word frequencies in a text file, with stop-word filtering.

## Features
- Case-insensitive counting, punctuation stripped
- Built-in English stop-word filter (optional)
- Top-N and minimum-length options
- No external dependencies

## Usage

```bash
python3 word_frequency_counter.py article.txt --top 20 --stopwords
python3 word_frequency_counter.py --help
```

## Tests

```bash
python3 -m unittest test_word_frequency_counter -v
```

## License

MIT
