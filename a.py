def a_star(start, goal):
    open_list = [start]     
    closed_list = []        
    g = {start: 0}          
    parent = {start: None} 

    def h(n):              
        return abs(n[0]-goal[0]) + abs(n[1]-goal[1]) 

    while open_list:
        
        current = min(open_list, key=lambda n: g[n] + h(n))

        if current == goal:
        
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1] 

        open_list.remove(current)
        closed_list.append(current)

        x, y = current
        neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]

        for n in neighbors:
            if 0 <= n[0] < 3 and 0 <= n[1] < 3:
                if n in closed_list:
                    continue
                new_g = g[current] + 1 

                if n not in open_list or new_g < g.get(n, 999):
                    parent[n] = current
                    g[n] = new_g
                    if n not in open_list:
                        open_list.append(n)

    return None 

path = a_star((0,0), (2,2))
print("Shortest Path found by A*:")
print(path)
