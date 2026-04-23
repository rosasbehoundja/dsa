# Exercice 1 -> Reverse a list
list1 = [100, 200, 300, 400, 500]
print(f"Reversed list -> {list1.reverse()}")

# Exercice 2 -> Concatenate two list index-wise
list1 = ["M", "na", "i", "Ke"]
list2 = ["y", "me", "s", "lly"]
result = list()
for i, j in zip(list1, list2):
    result.append(i+j)
print(f"Result -> {result}")

# Exercice 3 -> Turn every item of a list into its square
numbers = [1, 2, 3, 4, 5, 6, 7]
print(f"Squared list -> {[i*i for i in numbers]}")

# Exercice 4 -> Concatenate two in list in a following order
list1 = ["Hello ", "take "]
list2 = ["Dear", "Sir"]
result = list()
for i in list1:
    for j in list2:
        result.append(i+j)
print(f"Concatenate list -> {result}")

# Exercice 5 -> Iterate both list simultaneously
list1 = [10, 20, 30, 40]
list2 = [100, 200, 300, 400]
for x, y in zip(list1, list2[::-1]):
    print(x, y)

# Exercice 6 -> Remove empty strings from a the list of strings
list1 = ["Mike", "", "Emma", "Kelly", "", "Brad"]
list1 = list(filter(None, list1))
print(f"Clean List -> {list1}")

# Exercice 7 -> Add new item to list after a specified item
list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
list1[2][2].append(7000)
print("List after insertion ->", list1)

# Exercice 8 -> Extend nested list b y adding the sublist
list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"]
sub_list = ["h", "i", "j"]
list1[2][1][2].extend(sub_list)
print("List after extension ->", list1)

# Exercice 9 -> Replace list's item with new value if found
list1 = [5, 10, 15, 20, 25, 50, 20]
idx = list1.index(20)
list1[idx] = 200
print("List after update ->", list1)

# Exercice 10-> Remove all occurence of a specific item from the list
list1 = [5, 20, 15, 20, 25, 50, 20]
list1 = [i for i in list1 if i != 20]
print("List after removing all occurence ->", list1)
