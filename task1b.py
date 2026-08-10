n = int(input("Enter number of vertices: "))
graph = {}
for i in range(n):
    vertex = input("Enter vertex: ")
    neighbors = input(f"Enter neighbors of {vertex} (space-separated): ").split()
    graph[vertex] = neighbors
start = input("Enter starting vertex: ")
def dfs(graph, node, visited):
    visited.append(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
visited = []
dfs(graph, start, visited)
print("DFS Traversal:", " -> ".join(visited))