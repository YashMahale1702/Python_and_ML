from utils import database

USER_CHOICE = """
Enter:
- 'a' to add a book
- 'l' to list all books
- 'r' to mark a book as read
- 'd' to delete a book
- 'q' to quit

"""


def prompt_add_books():
    # inputs
    name, author = input(
        "Enter the name & author of the book (with , & no space!) : "
    ).split(",")
    database.add_book(name=name, author=author)


def prompt_read_books():
    name = input("Enter the name of the book to be read : ")
    database.mark_book_as_read(name=name)


def prompt_delete_books():
    name = input("Enter the name of the book to be deleted : ")
    database.delete_book(name=name)


def list_books():
    books = database.get_all_books()

    if books == []:
        print("No books found, Please add a book first.")
        return

    for book in books:
        read_str = "Yes" if book["read"] else "No"
        print(f"Book {book['name']} by {book['author']}, Read status -> {read_str}")


operations = {
    "a": prompt_add_books,
    "r": prompt_read_books,
    "d": prompt_delete_books,
    "l": list_books,
}


def menu():
    # NOTE : This is added to create a table spcifically for SQLite
    database.create_table()

    user_input = input(USER_CHOICE)

    while user_input != "q":
        # call the respective functions based on the user choice & matching value of dict

        operation_function = operations[user_input]
        # call function
        operation_function()

        user_input = input(USER_CHOICE)


if __name__ == "__main__":
    menu()
