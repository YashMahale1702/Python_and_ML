from utils.file_operations import read_from_file, save_to_file

save_to_file("I love python", "Data.txt")
content = read_from_file("Data.txt")

print(content)
