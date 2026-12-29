# word-counter

A small command-line tool that reads a text file and reports how many lines, words and characters it contains.

I built this while learning Python, to practise reading files, working with strings and parsing command-line arguments.

## What it does

- Counts lines, words and characters in any UTF-8 text file
- Can list the most common words with `--top`
- Prints a clear error if the file is missing or is not text

## How to run

```bash
python word_counter.py sample.txt
```

With the most common words:

```bash
python word_counter.py sample.txt --top 5
```

Example output:

```
File:       sample.txt
Lines:      4
Words:      31
Characters: 161

Top 5 words:
  is             4
  a              2
  it             2
  and            2
  python         1
```

## What I practised

- Reading a file with `open()` and `with`
- Splitting strings and cleaning punctuation
- Counting items with `collections.Counter`
- Command-line arguments with `argparse`
- Handling errors instead of crashing

## Next step

Add a mode that counts a whole folder of files at once.
