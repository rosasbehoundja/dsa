########################################################
# Create a list by an odd-index items from the first
# list and even index items from the second
l1 = [3, 9, 12, 15, 18, 21]
l2 = [4, 8, 12, 16, 20, 24, 28]

odd_elements = l1[1::2]
print("Elements at odds postions from list one ->", odd_elements)
even_elements = l2[0::2]
print("Elements at even positions from list two->", even_elements)
res = list()
res.extend(odd_elements)
res.extend(even_elements)
print("Elements of Final list                  ->", res)
print("<------------------------------------------------------>")
########################################################
# Remove and add item in a list
l1 = [34, 54, 67, 89, 11, 43, 94]
l1.pop(4)
print(f"List After removing element at index 4 {l1}")
l1.insert(2, 11)
print(f"List after Adding element at index 2 {l1}")
l1.append(11)
print(f"List after Adding element at last {l1}")
print("<------------------------------------------------------>")
########################################################
# Slice list into 3 equal chunks and reverse each chunk
sample_list = [11, 45, 8, 23, 14, 12, 78, 45, 89]
chunk_length = int(len(sample_list) / 3)
start = 0
end = chunk_length
for i in range(3):
    # indexes = slice(start, end)
    # print(indexes)
    list_chunk = sample_list[start:end]
    print("Chunk", i+1, list_chunk)
    print("After reversing it -> ", list(reversed(list_chunk)))
    start = end
    end += chunk_length
print("<------------------------------------------------------>")
########################################################
# Count the occurence of each element from a list
sample_list = [11, 45, 8, 11, 23, 45, 23, 45, 89]


def occurence(l: list):
    count_dict = dict()
    for i in l:
        if i in count_dict:
            count_dict[i] += 1
        else:
            count_dict[i] = 1
    print(count_dict)


occurence(sample_list)
print("<------------------------------------------------------>")
########################################################
# Create a Python set such that it shows the element from both lists in a pair
first_list = [2, 3, 4, 5, 6, 7, 8]
second_list = [4, 9, 16, 25, 36, 49, 64]
print(f"Result is -> {set(zip(first_list, second_list))}")
print("<------------------------------------------------------>")
########################################################
# Find the intersection (common) of two sets and remove those elements from the first set
first_set = {23, 42, 65, 57, 78, 83, 29}
second_set = {57, 83, 29, 67, 73, 43, 48}
print(f"Intersection is -> {first_set & second_set}")
print(f"First set after removing the common elements -> {first_set - (first_set & second_set)}")
print("<------------------------------------------------------>")
#######################################################
#  Checks if one set is a subset or superset of another set.
#  If found, delete all elements from that set
first_set = {57, 83, 29}
second_set = {57, 83, 29, 67, 73, 43, 48}
print(f"First set is subset of second set -> {first_set.issubset(second_set)}")
print(f"Second set is subset of the first set -> {second_set.issubset(first_set)}")
print(f"First set is super set of the second set -> {first_set.issuperset(second_set)}")
print(f"Second set is super set of the first set -> {second_set.issuperset(first_set)}")
print("<------------------------------------------------------>")
########################################################
# Iterate a given list and check if a given element exists as a key’s value in
# a dictionary. If not, delete it from the list
roll_number = [47, 64, 69, 37, 76, 83, 95, 97]
sample_dict = {'Jhon': 47, 'Emma': 69, 'Kelly': 76, 'Jason': 97}
for i in roll_number:
    if i in sample_dict.values():
        pass
    else:
        roll_number.remove(i)
print(f"After removing unwanted elements from list -> {roll_number}")
print("<------------------------------------------------------>")
#########################################################
# Get all values from the dictionary and add them to
# a list but don’t add duplicates

speed = {'jan': 47, 'feb': 52, 'march': 47, 'April': 44, 'May': 52,
         'June': 53, 'july': 54, 'Aug': 44, 'Sept': 54}
result = list()
for i in speed.values():
    if i not in result:
        result.append(i)

print(f"Result -> {result}")
print("<------------------------------------------------------>")
#########################################################
# Remove duplicates from a list and create a tuple
# and find the minimum and maximum number
sample_list = [87, 45, 41, 65, 94, 41, 99, 94]
unique = list()
for i in sample_list:
    if i not in unique:
        unique.append(i)
print(f"Unique items -> {unique}")
print(f"Tuple        -> {tuple(unique)}")
print(f"Max item     -> {max(unique)}")
print(f"Min item     -> {min(unique)}")
print("<----------------------------------------------------->")
