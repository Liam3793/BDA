

# Solutions

Use this folder to save your solutions when working locally.

Q1 Counter Loop

data = [10, 20, 30, 40, 50]

count = 0

for item in data:
    count += 1

print(count)

-----------------
Q2 Function


data = [10, 20, 30, 40, 50]

count = 0

for item in data:
    count += 1

print(count)


def my_len(data):
    count = 0
    for item in data:
        count += 1
    return count 

// In a separate file run the below:

from otherTestSolutions import my_len

print(my_len([10, 20, 30]))


-----------------------------------------------

Q3) What are time and space complexity of my_len?

Time complexity: O (n) because worst case is it traverses the length
of the array (n)

Space complexity is O(1) constant since not creating any additional 
permanent or temporary space

---------------------------------------------------

Q4) Find position of target value

data = [10, 20, 30, 40, 50]

num = 100
pointer = 0
for item in data:
    if item == num:
        print(pointer)
        break
    pointer += 1
else:
    print(-1)
    

-----------------------------------------------------

TASKS


1) Print exactly one row - header

import csv

with open("movies.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
            print(row)
            break

2) Print first 5 rows only

import csv

with open("movies.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    counter = 0
    for row in reader:
        print(row)
        counter +=1
        if counter == 5:
            break


3) Find and print the first movie where genres contain "Action"

import csv


with open("movies.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    target = "Action"
    for row in reader:
        if target in row[4]:
            print(row)
            break

4) 

Benefit - csv does all parsing for you, splits each line into commas.
Saves writing code logic for parsing

Limitation - returns each row as a plain list, so cols have to be accessed
 manually by numeric index row than by name can cause problems

 5)

 Time Complexity is O(n) Space complexity is O(1)

TASK - Find incorrect row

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