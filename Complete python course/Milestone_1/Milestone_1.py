movie_collection = []
# add movie, find movie by title, Delete movie by title, list all movies


def add_movie():
    # get the details
    movie_name, director, year = input(
        "Enter the movie name, director & year of release\n"
    ).split()

    movie_collection.append({"Movie": movie_name, "Director": director, "year": year})
    print(f"Added {movie_name} to DB.\n")


def delete_movie():
    movie_to_delete = input("Enter the movie name to delete\n")

    # search and delete
    for movie in movie_collection:
        cur_movie = movie["Movie"]

        if cur_movie == movie_to_delete:
            movie_collection.remove(movie)
            print(f"Deleted {movie['Movie']} from DB.\n")
            break


def find_movie_by_name():
    movie_to_find = input("Enter the movie name to find\n")

    # search
    for movie in movie_collection:
        cur_movie = movie["Movie"]

        if cur_movie == movie_to_find:
            print(f"Movie found : Details : \n{movie}\n")
            break


def list_movies():
    for movie in movie_collection:
        print(movie)


operations = {
    "a": add_movie,
    "d": delete_movie,
    "f": find_movie_by_name,
    "l": list_movies,
}


def main():
    print("Welcome...")

    while True:
        print("enter while")
        user_selection = str(
            input(
                "Enter a -> Add, d -> Delete, f -> Find movie, l -> list, q -> Quit App\n"
            )
        ).lower()

        # break the loop if user wants to quit
        if user_selection == "q":
            break

        # cond to check if the user selection is correct key in dict
        if (
            user_selection != "a"
            and user_selection != "d"
            and user_selection != "f"
            and user_selection != "l"
        ):
            continue

        # call the function based on the user selection
        operations[user_selection]()


# main
main()
