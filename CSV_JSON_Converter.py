import csv
import json

with open("data.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["id", "name", "age", "grade"])
    writer.writerow(["1", "Hussnain", "20", "A"])
    writer.writerow(["2", "Ali", "22", "B"])
    writer.writerow(["3", "Hassan", "21", "A+"])

data_list = []
with open("data.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        data_list.append(row)

with open("data.json", "w") as f:
    json.dump(data_list, f, indent=4)

print("CSV data has been converted to JSON and saved as data.json")