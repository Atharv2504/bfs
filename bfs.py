from collections import deque

def bfs(graph, start):
    visited = set()
    visited.add(start)
    queue = deque([start])

    while queue:
        current = queue.popleft()
        print(current, end=" ")

        for i in graph[current]:
            if i not in visited:
                visited.add(i)
                queue.append(i)



graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D':[], 'E': [], 'F': [], 'G': []
}
bfs(graph,'A')