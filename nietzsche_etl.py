"""
Nietzsche ETL — Assignment 1
============================

Build a small ETL pipeline:
    Extract   -> download "Beyond Good and Evil" from Project Gutenberg
    Transform -> strip the Gutenberg boilerplate, split the book into aphorisms
    Load      -> store the aphorisms in a SQLite database

Your job: fill in every function marked TODO. Work through them in order
(Task 1, Task 2, ...). After each one, run the tests:

    python test_nietzsche_etl.py

When all tests pass, run the whole pipeline:

    python nietzsche_etl.py

Everything here uses Python's standard library. Nothing to install.
"""

import os
import re
import sqlite3
import urllib.request

BOOK_URL = "https://www.gutenberg.org/cache/epub/4363/pg4363.txt"
RAW_PATH = "data/beyond_good_and_evil.txt"
DB_PATH = "nietzsche.db"


# ---------------------------------------------------------------------------
# EXTRACT
# ---------------------------------------------------------------------------

def download_book(url, dest_path):
    """
    Task 1: Download a text file, but only if we don't already have it.

    - If dest_path already exists, read it and return its text.
      (Don't download again. This is called caching.)
    - Otherwise, download the text from url, save it to dest_path,
      and return the text.

    Returns: the book's text as a string.

    Hints:
    - os.path.exists(path) tells you whether a file exists.
    - Make sure the folder exists first: os.makedirs(folder, exist_ok=True)
      where folder = os.path.dirname(dest_path)
    - urllib.request.urlopen(url).read() gives you bytes.
      Turn bytes into a string with .decode("utf-8-sig").
    - Open files with encoding="utf-8" when reading and writing.
    """
    # TODO: write your code here
    raise NotImplementedError("Task 1: download_book")


# ---------------------------------------------------------------------------
# TRANSFORM
# ---------------------------------------------------------------------------

def strip_gutenberg(raw_text):
    """
    Task 2: Keep only the book itself.

    Every Project Gutenberg file has a license header and footer. The book
    sits between two marker lines that look like this:

        *** START OF THE PROJECT GUTENBERG EBOOK BEYOND GOOD AND EVIL ***
        ...the book...
        *** END OF THE PROJECT GUTENBERG EBOOK BEYOND GOOD AND EVIL ***

    Return only the text between the markers, with whitespace stripped
    from both ends. Leave the marker lines themselves out.

    Hints:
    - raw_text.find("*** START OF") gives the position where it starts.
    - After finding the START marker, skip to the end of that line:
      raw_text.find("\\n", start_position) finds the next newline.
    - Slice the string: text[a:b]
    - .strip() removes whitespace from both ends.
    """
    # TODO: write your code here
    raise NotImplementedError("Task 2: strip_gutenberg")


def split_aphorisms(body_text):
    """
    Task 3: Split the book into numbered aphorisms.

    In the book, each aphorism starts on a new line with its number,
    a period and a space:

        1. The Will to Truth, which is to tempt us to many a hazardous
        enterprise, ...

        2. "How COULD anything originate out of its opposite? ...

    Return a list of (number, text) tuples, in order:

        [(1, "The Will to Truth, which is to tempt us to many a hazardous enterprise, ..."),
         (2, '"How COULD anything originate out of its opposite? ...'),
         ...]

    Rules:
    - number is an int, not a string.
    - text should NOT include the number prefix ("1. ").
    - Join each aphorism's lines into ONE line with single spaces.
      Line breaks and repeated spaces collapse to one space.
    - Ignore everything before aphorism 1 (the preface).
    - Drop chapter headings: lines starting with "CHAPTER", such as
      "CHAPTER II. THE FREE SPIRIT". Otherwise they'd get glued onto
      the end of the aphorism before them.

    Hints:
    - Go line by line: for line in body_text.splitlines()
    - re.match(r"^(\\d+)\\. (.*)", line) matches a line that starts
      an aphorism. match.group(1) is the number, match.group(2) the rest.
    - Keep a "current" aphorism. When a new number appears, save the
      current one to your results and start a new one.
    - Don't forget to save the LAST aphorism after the loop ends.
    - " ".join(text.split()) collapses all whitespace to single spaces.
    """
    # TODO: write your code here
    raise NotImplementedError("Task 3: split_aphorisms")


def count_words(text):
    """
    Task 4: Return how many words are in text.

    A "word" is anything separated by whitespace, so
    "Truth is a woman--what then?" has 5 words.

    Hint: one line of code.
    """
    # TODO: write your code here
    raise NotImplementedError("Task 4: count_words")


# ---------------------------------------------------------------------------
# LOAD
# ---------------------------------------------------------------------------

def create_table(conn):
    """
    Task 5: Create the aphorisms table, if it doesn't already exist.

    Columns:
        number      INTEGER, the primary key
        text        TEXT, not null
        word_count  INTEGER, not null

    Hints:
    - CREATE TABLE IF NOT EXISTS ...
    - Run SQL with conn.execute("...")
    - Save the change with conn.commit()
    """
    # TODO: write your code here
    raise NotImplementedError("Task 5: create_table")


def load_aphorisms(conn, aphorisms):
    """
    Task 6: Insert the aphorisms into the table.

    aphorisms is the list of (number, text) tuples from split_aphorisms.
    For each one, also store its word count (use count_words).

    Running the pipeline twice must NOT create duplicates or crash.
    Use INSERT OR REPLACE so a re-run overwrites existing rows.

    Returns: the number of rows loaded.

    Hints:
    - Build a list of (number, text, word_count) tuples first.
    - conn.executemany(sql, rows) runs one statement per row.
    - Use ? placeholders in the SQL, never f-strings:
        "INSERT OR REPLACE INTO aphorisms (number, text, word_count) VALUES (?, ?, ?)"
    - conn.commit() at the end.
    """
    # TODO: write your code here
    raise NotImplementedError("Task 6: load_aphorisms")


# ---------------------------------------------------------------------------
# Provided for you: no changes needed below this line
# ---------------------------------------------------------------------------

def run_queries(conn, sql_path="queries.sql"):
    """Run each query in queries.sql and print its results."""
    with open(sql_path, encoding="utf-8") as f:
        sql = f.read()
    for statement in sql.split(";"):
        lines = [l for l in statement.strip().splitlines() if not l.strip().startswith("--")]
        query = "\n".join(lines).strip()
        if not query:
            continue
        print("\n" + query)
        print("-" * 40)
        for row in conn.execute(query).fetchall():
            print(row)


def main():
    print("Extract: downloading book...")
    raw = download_book(BOOK_URL, RAW_PATH)
    print(f"  {len(raw):,} characters")

    print("Transform: cleaning and splitting...")
    body = strip_gutenberg(raw)
    aphorisms = split_aphorisms(body)
    print(f"  {len(aphorisms)} aphorisms found (the book has 296)")

    print("Load: writing to SQLite...")
    conn = sqlite3.connect(DB_PATH)
    create_table(conn)
    loaded = load_aphorisms(conn, aphorisms)
    print(f"  {loaded} rows loaded into {DB_PATH}")

    print("\nQueries:")
    run_queries(conn)
    conn.close()


if __name__ == "__main__":
    main()
