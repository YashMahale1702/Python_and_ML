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

filename = "books.txt"


def add_book(name, author):
    with open(filename, "a") as file:
        file.write(f"{name},{author},{False}\n")


def delete_book(name):
    # update the list locally
    books = get_all_books()

    books = [book for book in books if book["name"] != name]

    # update the same to the file
    _save_all_books(books=books)


def get_all_books():
    # this is to check if the file exists or not
    try:
        with open(filename, "r") as file:
            # file_content is a list of lines
            file_content = file.readlines()

            # iterate all the lines and create a tuple (name, author, read)
            # [(name, author, read), (), ...]
            lines = [line.strip().split(",") for line in file_content]
    except FileNotFoundError:
        print("File not found, Please add a book first.")
        return []
    else:
        # return the list [{}] dict comprehension using the lines -> [[], []...]
        return [
            {
                "name": book[0],
                "author": book[1],
                "read": True if book[2] == "True" else False,
            }
            for book in lines
        ]


def _save_all_books(books):
    with open(filename, "w") as file:
        for book in books:
            file.write(f"{book['name']},{book['author']},{book['read']}\n")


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
