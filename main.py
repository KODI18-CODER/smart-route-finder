import heapq

# Dijkstra with path
def dijkstra(graph, start):
    pq = [(0, start)]
    distances = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}

    distances[start] = 0

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node]:
            new_distance = current_dist + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                parent[neighbor] = current_node
                heapq.heappush(pq, (new_distance, neighbor))

    return distances, parent


# Get path
def get_path(parent, target):
    path = []
    while target:
        path.append(target)
        target = parent[target]
    return path[::-1]


# Take input from user
def take_input():
    graph = {}
    n = int(input("Enter number of nodes: "))

    for _ in range(n):
        node = input("Enter node: ")
        edges = int(input(f"How many connections from {node}? "))

        graph[node] = []

        for _ in range(edges):
            neighbor = input("Enter neighbor: ")
            weight = int(input("Enter distance: "))
            graph[node].append((neighbor, weight))

    return graph


# Main function
def main():
    graph = take_input()

    start = input("Enter start node: ")
    end = input("Enter destination node: ")

    distances, parent = dijkstra(graph, start)

    if distances[end] == float('inf'):
        print("No path found")
    else:
        print("Shortest Distance:", distances[end])
        print("Path:", get_path(parent, end))


main()