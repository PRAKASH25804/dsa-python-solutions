"""BFS shortest path in an unweighted graph — O(V + E)."""
from collections import deque


def bfs_shortest_path(graph, start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        node, path = queue.popleft()
        if node == goal:
            return path
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, path + [neighbour]))
    return None


if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert bfs_shortest_path(graph, "A", "D") in (["A", "B", "D"], ["A", "C", "D"])
    print("ok")
