# Solutions

Use this folder to save your own Session 2 solutions when working locally.

Suggested files:

- `exercise-02-01.py`
- `exercise-02-02.py`
- `exercise-02-homework.py`

This folder is intentionally empty except for this README.


<!-- TASK 1 - PRINT FIELD NAMES -->

import csv

count = 0

with open("movies.csv", "r") as file:
    reader  = csv.DictReader(file)
    print(reader.fieldnames)


<!-- TASK 2 - PRINT FIRST 5 ROWS -->

import csv

with open("movies.csv", "r") as file:
    reader  = csv.DictReader(file)
    counter = 0
    for row in reader:
        print(row)
        counter += 1
        if counter == 5:
            break

<!-- TASK 3 COUNT HOW MANY FROM USA -->

import csv

with open("movies.csv", "r") as file:
    reader  = csv.DictReader(file)
    counter = 0
    for row in reader:
        if row["country"] == "USA":
            counter +=1

    print(counter)
        

<!-- TASK 4 - PRINT FIRST MOVIE GENTRE EXACTLY 'ACTION'  -->

import csv

with open("movies.csv", "r") as file:
    reader  = csv.DictReader(file)
    for row in reader:
        if  row["genres"] == "Action":
            print(row)
            break
        
<!-- TASK 5 - PRINT FIRST MOVE GENRE CONTAINS 'ACTION'-->

import csv

with open("movies.csv", "r") as file:
    reader  = csv.DictReader(file)
    for row in reader:
        if "Action" in row["genres"]:
            print(row)
            break


WORKSHEETS


<!-- TASK 2 Find missing vals by column and print where they are -->

import csv

with open("studio_ghibli_movies.csv", "r") as file:
    reader  = csv.DictReader(file)
    movies = list(reader)

for i, movie in enumerate(movies, start=1):
    for key, value in movie.items():
        if value.strip() == "":
            print(f"ID; {movie['movie_id']} | Title: {movie['title']} | Missing: movie{key} ")
