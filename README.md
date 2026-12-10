# Phone Dies at 1%

[![phone-dies-at-1-20261210](https://img.shields.io/badge/phone--dies--at--1--20261210-entry-blue)](https://github.com/katsumitasachiko-afk/phone-dies-at-1-20261210)

This entry is a one-line joke for the Phone Dies at 1% contest. The sentence is:

> My phone died at 1% as I tried to pay for milk, so I waved the black screen at the reader and made the checkout beep myself in panic.

## How it works

`main.py` locates `sentence.txt` relative to the script's own directory, so it does not depend on the current working directory. It reads the sentence as UTF-8 and writes it without adding a trailing newline to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR`.

For local testing, if `MAKEFUN_OUTPUT_DIR` is not set, the program uses an `output` directory beside `main.py`.

## Run locally

From the repository directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/phone-dies-output python3 main.py
```

The resulting file is `/tmp/phone-dies-output/entry.txt`.
