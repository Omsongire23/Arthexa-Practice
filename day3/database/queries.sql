-- Query 1: List all books by one author

SELECT * FROM books
WHERE author = 'George Orwell';


-- Query 2: Count books per author

SELECT author, COUNT(*) AS total_books
FROM books
GROUP BY author;


-- Query 3: Find books published before 2000

SELECT * FROM books
WHERE year < 2000;


-- Query 4: Sort books by publication year

SELECT * FROM books
ORDER BY year ASC;

-- Query 5: Display who borrowed which book

SELECT
    members.name AS member_name,
    books.title AS book_title,
    books.author AS author
FROM loans
INNER JOIN members
    ON loans.member_id = members.id
INNER JOIN books
    ON loans.book_id = books.id
ORDER BY loans.id;
