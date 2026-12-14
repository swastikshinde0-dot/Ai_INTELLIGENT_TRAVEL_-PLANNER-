# INTELLIGENT TRAVEL PLANNER
# Artificial Intelligence - Graph Search and Route Optimisation

# Store city connections:
# destination: (cost, time, distance)

graph = {
    'A': {
        'B': (300, 3, 120),
        'C': (450, 2, 150),
        'D': (250, 4, 180)
    },
    'B': {
        'A': (300, 3, 120),
        'E': (350, 2, 100),
        'F': (800, 3, 200)
    },
    'C': {
        'A': (450, 2, 150),
        'E': (200, 3, 90),
        'F': (500, 2, 130)
    },
    'D': {
        'A': (250, 4, 180),
        'E': (400, 2, 110)
    },
    'E': {
        'B': (350, 2, 100),
        'C': (200, 3, 90),
        'D': (400, 2, 110),
        'F': (250, 1, 70)
    },
    'F': {
        'B': (800, 3, 200),
        'C': (500, 2, 130),
        'E': (250, 1, 70)
    }
}


# Find all possible paths using DFS
def find_paths(graph, start, end, visited=None):

    if visited is None:
        visited = []

    visited = visited + [start]

    if start == end:
        return [visited]

    paths = []

    for city in graph[start]:
        if city not in visited:
            new_paths = find_paths(
                graph, city, end, visited
            )
            paths.extend(new_paths)

    return paths


# Calculate route totals
def calculate_route(graph, path):

    total_cost = 0
    total_time = 0
    total_distance = 0

    for i in range(len(path) - 1):

        city1 = path[i]
        city2 = path[i + 1]

        cost, time, distance = graph[city1][city2]

        total_cost += cost
        total_time += time
        total_distance += distance

    return total_cost, total_time, total_distance


# Main program
def travel_planner():

    print("\n================================")
    print("   INTELLIGENT TRAVEL PLANNER")
    print("================================")

    print("\nAvailable Cities: A, B, C, D, E, F")

    source = input("\nEnter Source City: ").upper()
    destination = input("Enter Destination City: ").upper()

    if source not in graph or destination not in graph:
        print("Invalid city entered!")
        return

    if source == destination:
        print("Source and destination cannot be the same!")
        return

    print("\nSelect Travel Preference:")
    print("1. Cheapest Route")
    print("2. Shortest Route")
    print("3. Fastest Route")

    choice = input("Enter your choice (1-3): ")

    preferences = {
        '1': ('Cheapest Route', 0),
        '2': ('Shortest Route', 2),
        '3': ('Fastest Route', 1)
    }

    if choice not in preferences:
        print("Invalid preference!")
        return

    preference, index = preferences[choice]

    # Find all possible routes
    paths = find_paths(graph, source, destination)

    if not paths:
        print("\nNo route available!")
        return

    # Calculate route details
    results = []

    for path in paths:
        cost, time, distance = calculate_route(graph, path)

        results.append({
            'path': path,
            'cost': cost,
            'time': time,
            'distance': distance
        })

    # Select best route
    best_route = min(
        results,
        key=lambda x: [
            x['cost'],
            x['time'],
            x['distance']
        ][index]
    )

    # Display output
    print("\n================================")
    print("        RECOMMENDED ROUTE")
    print("================================")

    print("Source:", source)
    print("Destination:", destination)
    print("Preference:", preference)

    print("\nRoute:", " -> ".join(best_route['path']))

    print("Total Cost: Rs.", best_route['cost'])
    print("Travel Time:", best_route['time'], "Hours")
    print("Total Distance:", best_route['distance'], "KM")

    # Display reason
    if index == 0:
        reason = "lowest total cost"
    elif index == 1:
        reason = "shortest travel time"
    else:
        reason = "shortest travel distance"

    print("\nReason: This route has the", reason,
          "among all available routes.")

    # Compare all routes
    print("\n================================")
    print("       ROUTE COMPARISON")
    print("================================")

    for result in sorted(
        results,
        key=lambda x: [
            x['cost'],
            x['time'],
            x['distance']
        ][index]
    ):
        print("\nRoute:", " -> ".join(result['path']))
        print("Cost: Rs.", result['cost'])
        print("Time:", result['time'], "Hours")
        print("Distance:", result['distance'], "KM")


# Execute program
travel_planner()
