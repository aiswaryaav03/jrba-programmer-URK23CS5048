from algorithms import binary_search, merge_sort, find_duplicates, top_k_heaviest
parcels = [
    {"id": 101, "weight": 5},
    {"id": 102, "weight": 12},
    {"id": 103, "weight": 8},
    {"id": 104, "weight": 3}
]

print(top_k_heaviest(parcels, 2))