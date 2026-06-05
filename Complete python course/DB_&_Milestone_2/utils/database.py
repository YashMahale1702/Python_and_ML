"""
This uses files to store the data
operations
- 'a' to add a book
- 'l' to list all books
- 'r' to mark a book as read
- 'd' to delete a book
- 'q' to quit
"""

# from typing import List, Dict, Union

from .database_connection import DatabaseConnection

database_name = "data.db"


def create_table():
    with DatabaseConnection(database_name) as connection:
        cursor = connection.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS books(name text primary key, author text, read integer)"
        )


def add_book(name, author):
    with DatabaseConnection(database_name) as connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO books VALUES(?, ?, 0)", (name, author))


def get_all_books():
    with DatabaseConnection(database_name) as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM books")

        # conversion [{}] from # cursor.fetchall() returns [(name, auth, read), (), ...]
        books = [
            {"name": book[0], "author": book[1], "read": int(book[2])}
            for book in cursor.fetchall()
        ]

    return books


def delete_book(name):
    with DatabaseConnection(database_name) as connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM books WHERE name=?", (name,))


def mark_book_as_read(name):
    with DatabaseConnection(database_name) as connection:
        cursor = connection.cursor()
        cursor.execute("UPDATE books SET read=1 WHERE name=(?)", (name,))


if __name__ == "__main__":
    print("Database file called")
    create_table()
