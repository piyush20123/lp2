graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

visited = set()  

def dfs(node):
    if node not in visited:           
        print(node, end=' ')          
        visited.add(node)             
        for neighbour in graph[node]: 
            dfs(neighbour)            


print("DFS Traversal:")
dfs('A')


from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def bfs(start):
    visited = set()          
    queue = deque([start])   
    visited.add(start)       

    while queue:             
        node = queue.popleft()
        print(node, end=' ')  
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

print("\nBFS Traversal:")
bfs('A')
