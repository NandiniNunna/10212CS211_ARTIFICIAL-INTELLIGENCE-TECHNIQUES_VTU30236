from collections import deque
n=int(input("enter the number of vertices:"))
graph={}
for i in range(n):
    vertex=input("enter vertex:")
    neighbors=input(f"Enter neighbors of {vertex}(space-separated):").split()
    graph[vertex]=neighbors
start=input("enter the starting vertex:")
def bfs(graph,start):
    visited=[]
    queue=deque([start])
    while queue:
        node=queue.popleft()
        if node not in visited:
            visited.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    return visited
print("BFS traversal:","->".join(bfs(graph,start)))            