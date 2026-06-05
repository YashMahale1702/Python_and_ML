import csv
import json

my_dict = []

with open("csv_file.txt", "r") as f:
    file_content = csv.reader(f)
    for line in file_content:
        my_dict.append({"club": line[0], "city": line[1], "country": line[2]})

with open("json_file.txt", "w") as f:
    json.dump(my_dict, f)
