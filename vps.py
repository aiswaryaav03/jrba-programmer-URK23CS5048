
import csv
from models import Hub, make_parcel
import argparse
import sys
from collections import Counter
import json
import os
import heapq

def load_bookings(path):
    hub = Hub("Main Hub")
    rejected = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)

        for line_number, row in enumerate(reader, start=1):

            # Skip the header
            if line_number == 1:
                continue

            # Skip empty lines
            if not row or (len(row) == 1 and not row[0].strip()):
                continue

            # Remove extra spaces
            row = [value.strip() for value in row]

            # Check number of columns
            if len(row) != 5:
                rejected.append({
                    "line": line_number,
                    "reason": "Expected 5 values"
                })
                continue

            parcel_id, sender, destination, weight, service = row

            # Check whether weight is numeric
            try:
                weight = float(weight)
            except ValueError:
                rejected.append({
                    "line": line_number,
                    "reason": "Weight must be numeric"
                })
                continue

            # Create and add parcel
            try:
                parcel = make_parcel(
                    parcel_id, sender, destination, weight, service
                )
                hub.add(parcel)

            except ValueError as error:
                rejected.append({
                    "line": line_number,
                    "reason": str(error)
                })

    return hub, rejected

def show_summary(hub, rejected):
    total_charge = hub.total_revenue()

    services = Counter(parcel.service for parcel in hub)

    service_summary = ", ".join(
        f"{service}={services[service]}"
        for service in sorted(services)
    )

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {total_charge}")
    print(f"By service: {service_summary}")

def export_bookings(hub, rejected, output_path):
    data = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub]
    }

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"Wrote {output_path} ({len(hub)} parcels)")


def find_route(start, destination, roads_path):
    graph = {}

    # Build the road graph
    with open(roads_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            source = row["from"].strip()
            target = row["to"].strip()
            distance = int(row["km"])

            graph.setdefault(source, []).append((target, distance))
            graph.setdefault(target, []).append((source, distance))

    # Validate towns after reading all roads
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if destination not in graph:
        raise ValueError(f"Unknown town: {destination}")

    # Dijkstra's shortest path algorithm
    distances = {start: 0}
    previous = {}
    queue = [(0, start)]

    while queue:
        current_distance, town = heapq.heappop(queue)

        if current_distance > distances[town]:
            continue

        if town == destination:
            break

        for neighbour, distance in graph.get(town, []):
            new_distance = current_distance + distance

            if new_distance < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_distance
                previous[neighbour] = town
                heapq.heappush(queue, (new_distance, neighbour))

    if destination not in distances:
        return None

    # Reconstruct the shortest path
    path = []
    town = destination

    while town != start:
        path.append(town)
        town = previous[town]

    path.append(start)
    path.reverse()

    return path, distances[destination]




def main(argv=None):
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(
        dest="command", required=True
    )

    # Summary command
    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("bookings")

    # Export command
    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")

    # Route command
    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("destination")
    route_parser.add_argument(
        "--roads", default="data/roads.csv"
    )

    args = parser.parse_args(argv)

    if args.command in ["summary", "export"]:
        try:
            hub, rejected = load_bookings(args.bookings)
        except FileNotFoundError:
            print(
                f"Error: file not found: {args.bookings}",
                file=sys.stderr
            )
            return 1

        if args.command == "summary":
            show_summary(hub, rejected)
        else:
            export_bookings(hub, rejected, args.output)

    elif args.command == "route":
        try:
            result = find_route(
                args.start, args.destination, args.roads
            )
        except FileNotFoundError:
            print(
                f"Error: file not found: {args.roads}",
                file=sys.stderr
            )
            return 1
        except ValueError as error:
            print(f"Error: {error}", file=sys.stderr)
            return 1

        if result is None:
            print(
                f"No route from {args.start} to {args.destination}"
            )
        else:
            path, distance = result
            print(f"{' -> '.join(path)} ({distance} km)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
