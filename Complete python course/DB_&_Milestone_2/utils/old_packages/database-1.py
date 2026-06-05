"""
This uses in-memory, List to store the data

operations
- 'a' to add a book
- 'l' to list all books
- 'r' to mark a book as read
- 'd' to delete a book
- 'q' to quit
"""

# from typing import List, Dict, Union

books = []


def add_book(name, author):
    books.append({"name": name, "author": author, "read": False})


def delete_book(name):
    global books
    books = [book for book in books if book["name"] != name]


def get_all_books():
    return books


def mark_book_as_read(name):
    for book in books:
        if book["name"] == name:
            book["read"] = True
