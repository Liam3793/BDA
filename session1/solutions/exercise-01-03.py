import csv

with open("movies.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    header = next(reader)
    expected_columns = len(header)

    for i, row in enumerate(reader):
        if len(row) != expected_columns:
            print(f"Issue at row {i}: {row}")

        for j, value in enumerate(row):
            if value == "":
                print(f"Missing value at row {i}, column {j} ({header[j]})")


