def binary_search(sorted_items, target):
    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2

        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1
def merge_sort(items, key=None):
    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2

    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    result = []
    i = 0
    j = 0

    get_key = key if key is not None else lambda x: x

    while i < len(left) and j < len(right):
        if get_key(left[i]) <= get_key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
def find_duplicates(ids):
    seen = set()
    duplicates = set()

    for item in ids:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return list(duplicates)
def top_k_heaviest(parcels, k):
    if k <= 0:
        return []

    return sorted(
        parcels,
        key=lambda parcel: parcel["weight"],
        reverse=True
    )[:k]
def build_graph(rows):
    graph = {}

    for row in rows:
        start = row["from"]
        end = row["to"]
        distance = float(row["distance"])

        graph.setdefault(start, []).append((end, distance))
        graph.setdefault(end, []).append((start, distance))

    return graph