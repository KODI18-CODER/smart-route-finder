import heapq

# Dijkstra function with path tracking
def dijkstra(graph, start):
    pq = [(0, start)]  # (distance, node)
    
    # Initialize distances
    distances = {node: float('inf') for node in graph}
    
    # Store parent for path
    parent = {node: None for node in graph}
    
    distances[start] = 0

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node]:
            new_distance = current_dist + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                parent[neighbor] = current_node  # track path
                heapq.heappush(pq, (new_distance, neighbor))

    return distances, parent


# Function to get path
def get_path(parent, target):
    path = []
    
    while target:
        path.append(target)
        target = parent[target]
    
    return path[::-1]  # reverse


# Graph (sample)
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', 5), ('D', 10)],
    'C': [('E', 3)],
    'E': [('D', 4)],
    'D': []
}

# Run algorithm
distances, parent = dijkstra(graph, 'A')

# Output
print("Distance to D:", distances['D'])
print("Path:", get_path(parent, 'D'))