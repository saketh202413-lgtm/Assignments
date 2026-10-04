import csv
import heapq
import math


# ---------------------------------------
# Load road database
# ---------------------------------------
def load_graph(filename):
    graph = {}

  filename = "data/india_road_distances.csv"

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            origin = row["Origin"].strip()
            destination = row["Destination"].strip()
            distance = float(row["Distance"])

            if origin not in graph:
                graph[origin] = {}

            if destination not in graph:
                graph[destination] = {}

            # Undirected road
            graph[origin][destination] = distance
            graph[destination][origin] = distance

    return graph


# ---------------------------------------
# Coordinates of cities
# Used by A* heuristic
# ---------------------------------------
coordinates = {
    "Agra": (27.1767, 78.0081),
    "Ahmedabad": (23.0225, 72.5714),
    "Bengaluru": (12.9716, 77.5946),
    "Bhubaneswar": (20.2961, 85.8245),
    "Chennai": (13.0827, 80.2707),
    "Delhi": (28.6139, 77.2090),
    "Goa": (15.2993, 74.1240),
    "Hyderabad": (17.3850, 78.4867),
    "Jaipur": (26.9124, 75.7873),
    "Kanpur": (26.4499, 80.3319),
    "Kochi": (9.9312, 76.2673),
    "Kolkata": (22.5726, 88.3639),
    "Lucknow": (26.8467, 80.9462),
    "Mumbai": (19.0760, 72.8777),
    "Patna": (25.5941, 85.1376),
    "Pune": (18.5204, 73.8567),
    "Thiruvananthapuram": (8.5241, 76.9366),
    "Udaipur": (24.5854, 73.7125),
    "Varanasi": (25.3176, 82.9739),
    "Vishakhapatnam": (17.6868, 83.2185)
}


# ---------------------------------------
# Haversine distance
# Straight-line distance between cities
# ---------------------------------------
def heuristic(city, destination):

    lat1, lon1 = coordinates[city]
    lat2, lon2 = coordinates[destination]

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return 6371 * c


# ---------------------------------------
# A* Algorithm
# ---------------------------------------
def a_star(graph, start, destination):

    # g(n) = actual distance from start
    g_cost = {
        city: float("inf")
        for city in graph
    }

    # Stores previous city for reconstructing path
    previous = {
        city: None
        for city in graph
    }

    g_cost[start] = 0

    # Priority queue stores:
    # (f(n), city)
    #
    # f(n) = g(n) + h(n)

    priority_queue = []

    start_f = heuristic(start, destination)

    heapq.heappush(
        priority_queue,
        (start_f, start)
    )

    while priority_queue:

        current_f, current = heapq.heappop(priority_queue)

        # Destination reached
        if current == destination:
            break

        # Examine all neighboring cities
        for neighbor, road_distance in graph[current].items():

            new_g = g_cost[current] + road_distance

            # Found a better route
            if new_g < g_cost[neighbor]:

                g_cost[neighbor] = new_g

                previous[neighbor] = current

                h = heuristic(
                    neighbor,
                    destination
                )

                f = new_g + h

                heapq.heappush(
                    priority_queue,
                    (f, neighbor)
                )

    return g_cost, previous


# ---------------------------------------
# Reconstruct path
# ---------------------------------------
def get_path(previous, start, destination):

    path = []

    current = destination

    while current is not None:

        path.append(current)

        current = previous[current]

    path.reverse()

    # No path exists
    if not path or path[0] != start:
        return []

    return path


# ---------------------------------------
# Main program
# ---------------------------------------
def main():

    filename = "data/india_road_distances.csv"

    graph = load_graph(filename)

    print("====================================")
    print("       INDIA A* ROUTE FINDER")
    print("====================================")

    print("\nAvailable cities:")
    print(", ".join(sorted(graph.keys())))

    start = input("\nEnter source city: ").strip()

    destination = input("Enter destination city: ").strip()

    # Check source
    if start not in graph:
        print("\nSource city not found.")
        return

    # Check destination
    if destination not in graph:
        print("\nDestination city not found.")
        return

    # Check coordinates
    if start not in coordinates:
        print("\nCoordinates not available for source city.")
        return

    if destination not in coordinates:
        print("\nCoordinates not available for destination city.")
        return

    # Run A*
    distances, previous = a_star(
        graph,
        start,
        destination
    )

    # Reconstruct path
    path = get_path(
        previous,
        start,
        destination
    )

    # No route
    if not path:

        print(
            f"\nNo route found from "
            f"{start} to {destination}."
        )

        return

    # -----------------------------------
    # Output
    # -----------------------------------

    print("\n====================================")
    print("             A* RESULT")
    print("====================================")

    print("\nSource:")
    print(start)

    print("\nDestination:")
    print(destination)

    print("\nBest path:")

    print(" -> ".join(path))

    print(
        f"\nTotal distance: "
        f"{distances[destination]:.0f} km"
    )

    print("\n====================================")


if __name__ == "__main__":
    main()
