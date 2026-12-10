# Time and Space Complexity Analysis
| Function | Time Complexity | Space Complexity | Reason |
|---|---|---|---|
| binary_search() | O(log n) | O(1) | The search space is divided into half in each iteration. |
| merge_sort() | O(n log n) | O(n) | The list is divided into halves, sorted recursively, and merged. |
| find_duplicates() | O(n + d log d) | O(n) | A set detects duplicates in one traversal, then the d duplicate IDs are sorted. |
| top_k_heaviest() | O(n log n) | O(n) | All parcels are sorted by weight in descending order and ID in ascending order. |
| shortest_route() | O((V + E) log V) | O(V) | Dijkstra's algorithm uses a priority queue to find the shortest route. |
## Benchmark Observations

- List membership becomes slower as the number of elements increases.
- Binary search grows slowly because it divides the search space in half.
- Set membership is very fast because sets use hashing for lookups.