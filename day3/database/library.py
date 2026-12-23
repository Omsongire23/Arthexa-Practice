import sqlite3

# Connect to the database
conn = sqlite3.connect("library.db")
conn.execute("PRAGMA foreign_keys = ON")

# Create a cursor
cursor = conn.cursor()

# Create books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER NOT NULL
)
""")

# Create members table
cursor.execute("""
CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
)
""")

# Book records
books = [
    (1, "The Alchemist", "Paulo Coelho", 1988),
    (2, "Atomic Habits", "James Clear", 2018),
    (3, "1984", "George Orwell", 1949),
    (4, "Animal Farm", "George Orwell", 1945),
    (5, "The Great Gatsby", "F. Scott Fitzgerald", 1925)
]

# Member records
members = [
    (1, "Om"),
    (2, "Rahul"),
    (3, "Priya")
]

# Insert books
cursor.executemany(
    "INSERT OR IGNORE INTO books VALUES (?, ?, ?, ?)",
    books
)

# Insert members
cursor.executemany(
    "INSERT OR IGNORE INTO members VALUES (?, ?)",
    members
)

# Create loans table
cursor.execute("""
CREATE TABLE IF NOT EXISTS loans (
    id INTEGER PRIMARY KEY,
    book_id INTEGER NOT NULL,
    member_id INTEGER NOT NULL,
    FOREIGN KEY (book_id) REFERENCES books(id),
    FOREIGN KEY (member_id) REFERENCES members(id)
)
""")

# Loan records
loans = [
    (1, 1, 1),
    (2, 3, 2),
    (3, 5, 3)
]

# Insert loan records
cursor.executemany(
    "INSERT OR IGNORE INTO loans VALUES (?, ?, ?)",
    loans
)

# Save changes
conn.commit()

print("Library database initialized successfully.")

# Display books
print("\nBooks:")
cursor.execute("SELECT * FROM books")

for book in cursor.fetchall():
    print(book)

# Display members
print("\nMembers:")
cursor.execute("SELECT * FROM members")

for member in cursor.fetchall():
    print(member)

# Close connection
conn.close()

