from collections import deque

# --- Definisi graf berarah ---
graph = {
    1: [3, 6, 5],
    2: [4],
    3: [4],
    4: [],
    5: [6],
    6: [2, 4]
}

# --- DFS Rekursif ---
def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

# --- BFS Iteratif ---
def bfs(graph, start):
    visited = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            queue.extend(graph[node])
    return visited

# --- Jalankan DFS & BFS ---
print("Hasil DFS dari node 1:", dfs(graph, 1))
print("Hasil BFS dari node 1:", bfs(graph, 1))
