# Day 3 - Library Database using SQLite

## Objective

Understand relational databases, SQL queries, primary keys,
foreign keys and relationships using Python and SQLite.

## Technologies Used

- Python 3
- SQLite3
- SQL
- Ubuntu Linux

## Database Structure

### Books

- id (Primary Key)
- title
- author
- year

### Members

- id (Primary Key)
- name

### Loans

- id (Primary Key)
- book_id (Foreign Key)
- member_id (Foreign Key)

## Features Implemented

- Created three relational database tables.
- Inserted five books and three members.
- Created sample borrowing records.
- Implemented parameterized SQL queries.
- Enabled foreign key enforcement.
- Prevented duplicate ID insertion.

## SQL Queries Implemented

1. Retrieve books by a specific author.
2. Count books per author using GROUP BY.
3. Find books published before 2000.
4. Sort books by publication year.
5. Retrieve borrowing details using INNER JOIN.

## How to Run

    python3 library.py
    sqlite3 -header -column library.db < queries.sql

## Key Learnings

- Relational database design
- Primary and foreign keys
- SQL filtering and aggregation
- Table relationships
- Referential integrity
- Python database connectivity
