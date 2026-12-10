from algorithms import binary_search, merge_sort
print(merge_sort([5, 2, 8, 1, 3]))
students = [
    {"name": "Anu", "marks": 85},
    {"name": "Binu", "marks": 65},
    {"name": "Cathy", "marks": 95}
]

print(merge_sort(students, key=lambda x: x["marks"]))