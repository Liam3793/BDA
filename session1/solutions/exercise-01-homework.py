import csv

def safe_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None

def load_data(movies):
    with open(movies, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        header = next(reader)
        rows = list(reader)
        return header, rows
        
        
header, rows = load_data("movies.csv")


# # Task 2
# print(header)

# print(f"Number of columns: {len(header)}")

# print(f"Number of rows: {len(rows)}")

# #  Task 3

# print(header)
# counter = 0
# for row in rows:
#     print(row)
#     counter +=1
#     if counter == 2:
#         break

#  Task 4

# target = "Action"
# for row in rows:
#     if target in row[4]:
#         print(row)
#         break

# Task 5

# counter = 0
# total = 0

# for row in rows:
#     rating = safe_float(row[5])
#     if rating is None:
#         continue
#     total += rating
#     counter += 1

# average = total / counter 
# print(f"Average IMDb rating: {average:.2f}")

# Task 5

# counter = 0
# total = 0

# for row in rows:
#     runtime = safe_float(row[3])
#     if runtime is None:
#         continue
#     total += runtime
#     counter += 1

# average = total / counter 
# print(f"Average runtime min: {average:.2f}")

# Task 6

counter = 0
total = 0

for row in rows:
    rating = safe_float(row[5])
    if rating is None:
        continue
    if rating >= 8.0:
        counter += 1

print(f"Movies where  IMDb rating greater than 8: {counter}")