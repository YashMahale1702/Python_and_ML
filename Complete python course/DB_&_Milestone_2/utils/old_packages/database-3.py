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

import json

filename = "books.json"


def create_table():
    with open(filename, "w") as file:
        json.dump([], file)


def add_book(name, author):
    books = get_all_books()
    books.append({"name": name, "author": author, "read": False})

    _save_all_books(books=books)


def delete_book(name):
    # update the list locally
    books = get_all_books()
    books = [book for book in books if book["name"] != name]

    # update the same to the file
    _save_all_books(books=books)


def get_all_books():
    # to ensure the file is not empty, if empty return []
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except json.decoder.JSONDecodeError:
        return []
    except FileNotFoundError:
        return []


def _save_all_books(books):
    with open(filename, "w") as file:
        json.dump(books, file)


def mark_book_as_read(name):
    # update the list locally
    books = get_all_books()

    for book in books:
        if book["name"] == name:
            if book["read"] is False:
                book["read"] = True
            else:
                print("The selected book is already read.")
                return

    # update the same to the file
    _save_all_books(books=books)
