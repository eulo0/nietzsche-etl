# Nietzsche ETL: Assignment 1

Turn *Beyond Good and Evil* into a SQLite database, one row per aphorism.

## Files
- `nietzsche_etl.py`: the starter code. Fill in the 6 functions marked `TODO`.
- `test_nietzsche_etl.py`: the tests. Don't edit this file.
- `queries.sql`: Task 7, four SQL questions to answer.

## How to work
1. Put all three files in one folder. Open a terminal in that folder.
2. Run `python test_nietzsche_etl.py`. Task 1 will fail, which is expected.
3. Fill in `download_book`, then run the tests again. When Task 1 passes, the tests move on to Task 2, and so on.
4. When all 6 tasks pass, run `python nietzsche_etl.py`. It downloads the real book, builds `nietzsche.db`, and runs your queries.
5. Write the queries in `queries.sql`, then run the pipeline again to see the answers.

Each function's docstring explains what it should do and gives hints. Read the whole docstring before you start writing.

## Checkpoint
The real book has **296** aphorisms. If the pipeline reports a different number, the real file has something the test sample doesn't. Print a few aphorisms near the problem to find out what. Debugging real data like this is a normal part of data engineering.

## Stretch goals (optional)
- The book ends with a poem, "From the Heights", that probably got stuck onto aphorism 296. Detect it and cut it off.
- Add a `chapter` column: track which `CHAPTER` heading each aphorism falls under.

## Python version
Needs Python 3.8 or newer. Check with `python --version`. Everything else comes with Python.
