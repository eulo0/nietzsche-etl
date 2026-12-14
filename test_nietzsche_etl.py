"""
Tests for Assignment 1. Run with:

    python test_nietzsche_etl.py

Tests run in task order and stop at the first failure, so you can
work through the assignment one function at a time. None of them
need the internet.
"""

import os
import sqlite3
import sys
import tempfile
import unittest

import nietzsche_etl as etl

SAMPLE = """The Project Gutenberg eBook of Beyond Good and Evil

This eBook is for the use of anyone anywhere.

*** START OF THE PROJECT GUTENBERG EBOOK BEYOND GOOD AND EVIL ***

BEYOND GOOD AND EVIL

PREFACE

SUPPOSING that Truth is a woman--what then?

CHAPTER I. PREJUDICES OF PHILOSOPHERS


1. The Will to Truth, which is to tempt us to
many a hazardous   enterprise.

2. "How COULD anything originate
out of its opposite?"

3. Having kept a sharp eye on philosophers.

CHAPTER II. THE FREE SPIRIT


4. O sancta simplicitas! In what strange simplification
and falsification man lives!

*** END OF THE PROJECT GUTENBERG EBOOK BEYOND GOOD AND EVIL ***

Updated editions will replace the previous one.
"""

EXPECTED = [
    (1, "The Will to Truth, which is to tempt us to many a hazardous enterprise."),
    (2, '"How COULD anything originate out of its opposite?"'),
    (3, "Having kept a sharp eye on philosophers."),
    (4, "O sancta simplicitas! In what strange simplification and falsification man lives!"),
]


class T1_DownloadBook(unittest.TestCase):
    def test_uses_cached_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "book.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write("cached text")
            # The URL is fake: if your function tries to download, this fails.
            result = etl.download_book("http://invalid.invalid/book.txt", path)
            self.assertEqual(result, "cached text",
                             "If the file exists, read it instead of downloading.")


class T2_StripGutenberg(unittest.TestCase):
    def test_keeps_only_the_book(self):
        body = etl.strip_gutenberg(SAMPLE)
        self.assertTrue(body.startswith("BEYOND GOOD AND EVIL"),
                        f"Body should start right after the START marker, got: {body[:40]!r}")
        self.assertTrue(body.endswith("falsification man lives!"),
                        f"Body should end right before the END marker, got: {body[-40:]!r}")

    def test_markers_removed(self):
        body = etl.strip_gutenberg(SAMPLE)
        self.assertNotIn("***", body)
        self.assertNotIn("Project Gutenberg", body)


class T3_SplitAphorisms(unittest.TestCase):
    def setUp(self):
        self.result = etl.split_aphorisms(etl.strip_gutenberg(SAMPLE))

    def test_count(self):
        self.assertEqual(len(self.result), 4, f"Expected 4 aphorisms, got {len(self.result)}")

    def test_numbers_are_ints(self):
        self.assertEqual([n for n, _ in self.result], [1, 2, 3, 4])

    def test_text_joined_and_cleaned(self):
        for (n, got), (_, want) in zip(self.result, EXPECTED):
            self.assertEqual(got, want, f"Aphorism {n} text is off")

    def test_preface_ignored(self):
        self.assertNotIn("SUPPOSING", " ".join(t for _, t in self.result))

    def test_chapter_headings_dropped(self):
        self.assertNotIn("CHAPTER", " ".join(t for _, t in self.result))


class T4_CountWords(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(etl.count_words("Truth is a woman--what then?"), 5)
        self.assertEqual(etl.count_words("  spaces   everywhere  "), 2)
        self.assertEqual(etl.count_words(""), 0)


class T5_CreateTable(unittest.TestCase):
    def test_table_and_columns(self):
        conn = sqlite3.connect(":memory:")
        etl.create_table(conn)
        cols = [row[1] for row in conn.execute("PRAGMA table_info(aphorisms)")]
        self.assertEqual(cols, ["number", "text", "word_count"])

    def test_safe_to_run_twice(self):
        conn = sqlite3.connect(":memory:")
        etl.create_table(conn)
        etl.create_table(conn)  # should not crash


class T6_LoadAphorisms(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        etl.create_table(self.conn)

    def test_rows_loaded(self):
        n = etl.load_aphorisms(self.conn, EXPECTED)
        self.assertEqual(n, 4)
        rows = self.conn.execute(
            "SELECT number, text, word_count FROM aphorisms ORDER BY number").fetchall()
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[2], (3, "Having kept a sharp eye on philosophers.", 7))

    def test_no_duplicates_on_rerun(self):
        etl.load_aphorisms(self.conn, EXPECTED)
        etl.load_aphorisms(self.conn, EXPECTED)
        count = self.conn.execute("SELECT COUNT(*) FROM aphorisms").fetchone()[0]
        self.assertEqual(count, 4, "Running twice should not duplicate rows")


if __name__ == "__main__":
    loader = unittest.TestLoader()
    classes = [T1_DownloadBook, T2_StripGutenberg, T3_SplitAphorisms,
               T4_CountWords, T5_CreateTable, T6_LoadAphorisms]
    for i, cls in enumerate(classes, 1):
        print(f"\n=== Task {i}: {cls.__name__.split('_', 1)[1]} ===")
        result = unittest.TextTestRunner(verbosity=1).run(loader.loadTestsFromTestCase(cls))
        if not result.wasSuccessful():
            print(f"\nTask {i} isn't passing yet. Fix it before moving on.")
            sys.exit(1)
    print("\nAll tasks pass. Now run:  python nietzsche_etl.py")
