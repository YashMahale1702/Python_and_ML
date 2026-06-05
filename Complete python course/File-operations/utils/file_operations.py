def save_to_file(content, filename):
    with open(filename, "w") as file:
        file.write(content)


def read_from_file(filename):
    with open(filename, "r") as file:
        file_content = file.read()
    return file_content
