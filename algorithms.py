import csv
import re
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

    return sorted(duplicates)
def top_k_heaviest(parcels, k):
    if k <= 0:
        return []

    sorted_parcels = sorted(
        parcels,
        key=lambda parcel: (-parcel[1], parcel[0])
    )

    return [parcel[0] for parcel in sorted_parcels[:k]]
def build_graph(rows):
    graph = {}

    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = float(km)
        graph.setdefault(town_b, {})[town_a] = float(km)

    return graph
def shortest_route(graph, start, end):
    import heapq

    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    if start == end:
        return (0, [start])

    distances = {town: float("inf") for town in graph}
    distances[start] = 0

    previous = {}
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_town = heapq.heappop(priority_queue)

        if current_distance > distances[current_town]:
            continue

        if current_town == end:
            break

        for neighbour, distance in graph[current_town].items():
            new_distance = current_distance + distance

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                previous[neighbour] = current_town

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

    if distances[end] == float("inf"):
        return (None, [])

    route = []
    current = end

    while current != start:
        route.append(current)
        current = previous[current]

    route.append(start)
    route.reverse()

    return (distances[end], route)
def load_bookings(filename):
    with open(filename, newline="") as file:
        reader = csv.DictReader(file)
        bookings = list(reader)

    return bookings
def find_missing_bookings(bookings):
    missing = []

    for booking in bookings:
        if any(not value or not value.strip() for value in booking.values()):
            missing.append(booking)

    return missing
def find_duplicate_bookings(bookings):
    seen = set()
    duplicates = set()

    for booking in bookings:
        parcel_id = booking["parcel_id"].strip()

        if parcel_id in seen:
            duplicates.add(parcel_id)
        else:
            seen.add(parcel_id)

    return sorted(duplicates)
def find_invalid_weights(bookings):
    invalid = []

    for booking in bookings:
        try:
            weight = float(booking["weight_kg"].strip())

            if weight <= 0:
                invalid.append(booking["parcel_id"])

        except (ValueError, AttributeError):
            invalid.append(booking["parcel_id"])

    return invalid
def find_invalid_services(bookings):
    valid_services = {"standard", "express", "overnight", "fragile"}
    invalid = []

    for booking in bookings:
        service = (booking["service"] or "").strip().lower()

        if service not in valid_services:
            invalid.append(booking["parcel_id"])

    return invalid
def find_invalid_ids(bookings):
    invalid = []

    for booking in bookings:
        parcel_id = booking["parcel_id"].strip()

        if not re.fullmatch(r"VPS\d{4}", parcel_id):
            invalid.append(parcel_id)

    return invalid
def validate_bookings(bookings):
    return {
        "missing": find_missing_bookings(bookings),
        "duplicates": find_duplicate_bookings(bookings),
        "invalid_weights": find_invalid_weights(bookings),
        "invalid_services": find_invalid_services(bookings),
        "invalid_ids": find_invalid_ids(bookings)
    }