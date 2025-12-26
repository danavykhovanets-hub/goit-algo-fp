import heapq


def dijkstra_with_heap(graph, start):
    
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0

    heap = [(0, start)]

    visited = set()

    while heap:
        current_distance, current_vertex = heapq.heappop(heap)

        if current_vertex in visited:
            continue
        visited.add(current_vertex)

        if current_distance == float('infinity'):
            break
        for neighbor, weight in graph[current_vertex].items():
            if neighbor in visited:
                continue

            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))

    return distances


def main():
    graph = {
        'A': {'B': 5, 'C': 10},
        'B': {'A': 5, 'D': 3},
        'C': {'A': 10, 'D': 2},
        'D': {'B': 3, 'C': 2, 'E': 4},
        'E': {'D': 4}
    }

    start = input("Введіть початкову вершину (наприклад A): ").strip()

    if start not in graph:
        print("Такої вершини немає в графі.")
        return

    result = dijkstra_with_heap(graph, start)
    print("Найкоротші відстані від вершини", start, ":")
    print(result)


if __name__ == "__main__":
    main()