# numbers = [1, 2, 3]

# for number in numbers:
#     print(number)


# -----------------------------


# numbers = [1, 2, 3]

# it = iter(numbers)

# print(next(it)) # 1
# print(next(it))  # 2
# print(next(it))  # 3

# -----------------------------

with open("les_miserables.txt", "r", encoding="utf-8") as file:
    it = iter(file)
    print(next(it))
    print(next(it))
