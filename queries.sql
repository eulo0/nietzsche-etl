-- Task 7: Write a SQL query under each question.
-- End each query with a semicolon. They run automatically at the end of
-- `python nietzsche_etl.py`. The first one is done as an example.

-- Q0 (example): How many aphorisms are there?
SELECT COUNT(*) FROM aphorisms;

-- Q1: What is the average word count? Round it to 1 decimal place.
--     Hint: AVG() and ROUND(value, 1)


-- Q2: Which 5 aphorisms are the longest? Show number and word_count.
--     Hint: ORDER BY ... DESC, LIMIT


-- Q3: How many aphorisms mention "truth"? (any capitalization)
--     Hint: LOWER(text) LIKE '%truth%'


-- Q4: Show the number and full text of the SHORTEST aphorism.

