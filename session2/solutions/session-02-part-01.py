import csv

with open("movies.csv", "r") as file:
    reader  = csv.DictReader(file)
    for row in reader:
        if  row["genres"] == "Action":
            print(row)
            break
        

