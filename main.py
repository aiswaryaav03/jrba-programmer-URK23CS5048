from algorithms import binary_search, merge_sort, find_duplicates, top_k_heaviest, build_graph
roads = [
    {"from": "A", "to": "B", "distance": "10"},
    {"from": "B", "to": "C", "distance": "20"}
]

print(build_graph(roads))