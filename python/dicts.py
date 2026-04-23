# Exercice 1 -> Convert two lists into a dictionnary
keys = ['Ten', 'Twenty', 'Thirty']
values = [10, 20, 30]
dic = dict(zip(keys, values))
print("Dictionnary ->", dic)

# Exercice 2 -> Merge two Python dictionaries into one
dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30}
dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}
print("Merged dict ->", {**dict1, **dict2})

# Exercice 3 -> Print the value of the key "history" in the following dict
sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print("History value -> ", sampleDict["class"]["student"]["marks"]["history"])

# Exercice 4 -> Initialize dictionary with default values
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}
new_dict = dict().fromkeys(employees, defaults)
print("New Dict -> ", new_dict)

# Exercice 5 -> Create a dictionary by extracting the keys from a given dictionary
sample_dict = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"}
keys = ["name", "salary"]
sample_dict = {k: sample_dict[k] for k in keys}
print("Extract dictionnary -> ", sample_dict)

# Exercice 6 -> Delete a list of keys from a dictionnary
sample_dict = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"}
keys = ["name", "salary"]
res = dict()
for k in keys:
    sample_dict.pop(k)
print("Dictionnary after deleting -> ", sample_dict)

# Exercice 7 -> Check if value in Dictionnary
sample_dict = {'a': 100, 'b': 200, 'c': 300}
if 200 in sample_dict.values():
    print("200 is in the Dictionnary")

# Exercice 7 -> Rename key of a dictionnary
sample_dict = {
  "name": "Kelly",
  "age": 25,
  "salary": 8000,
  "city": "New york"
}
value = sample_dict["city"]
sample_dict.pop("city")
sample_dict["location"] = value
print("Dictionnary after updating -> ", sample_dict)

# Exercice 8 -> Get the key of the min value of a given dictionnary
sample_dict = {
  'Physics': 82,
  'Math': 65,
  'history': 75
}
min_values = min(sample_dict.values())
for i in sample_dict.keys():
    if sample_dict[i] == min_values:
        key_ = i
        break
print("Min key -> ", key_)

# Exercice 9 -> Change the value of a key in a nested dictionnary
sample_dict = {
    'emp1': {'name': 'Jhon', 'salary': 7500},
    'emp2': {'name': 'Emma', 'salary': 8000},
    'emp3': {'name': 'Brad', 'salary': 500}
}
sample_dict["emp3"]["salary"] = 8500
print("Changed Dictionnary -> ", sample_dict)
