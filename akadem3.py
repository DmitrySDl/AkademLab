from collections import deque


graph = {
    'Arad': {'Zerind': 75, 'Sibiu': 140, 'Timisoara': 118},
    'Zerind': {'Arad': 75, 'Oradea': 71},
    'Oradea': {'Zerind': 71, 'Sibiu': 151},
    'Sibiu': {'Arad': 140, 'Oradea': 151, 'Fagaras': 99, 'Rimnicu Vilcea': 80},
    'Timisoara': {'Arad': 118, 'Lugoj': 111},
    'Lugoj': {'Timisoara': 111, 'Mehadia': 70},
    'Mehadia': {'Lugoj': 70, 'Drobeta': 75},
    'Drobeta': {'Mehadia': 75, 'Craiova': 120},
    'Craiova': {'Drobeta': 120, 'Rimnicu Vilcea': 146, 'Pitesti': 138},
    'Rimnicu Vilcea': {'Sibiu': 80, 'Craiova': 146, 'Pitesti': 97},
    'Fagaras': {'Sibiu': 99, 'Bucuresti': 211},
    'Pitesti': {'Rimnicu Vilcea': 97, 'Craiova': 138, 'Bucuresti': 101},
    'Bucuresti': {'Fagaras': 211, 'Pitesti': 101, 'Giurgiu': 90, 'Urziceni': 85},
    'Giurgiu': {'Bucuresti': 90},
    'Urziceni': {'Bucuresti': 85, 'Hirsova': 98, 'Vaslui': 142},
    'Hirsova': {'Urziceni': 98, 'Eforie': 86},
    'Eforie': {'Hirsova': 86},
    'Vaslui': {'Urziceni': 142, 'Iasi': 92},
    'Iasi': {'Vaslui': 92, 'Neamt': 87},
    'Neamt': {'Iasi': 87}
}



def bfs(start, goal):
        queue = deque([(start, [start])])
        visited = {start}
        expended = 0

        while queue:
            current, path = queue.popleft()
            expended += 1

            if current == goal:
                return path, expended

            for next_city in graph[current]:
                if next_city not in visited:
                    visited.add(next_city)
                    queue.append((next_city, path + [next_city]))

        return None

def cost(path):
    total = 0
    for i in range(len(path) - 1):
        total += graph[path[i]][path[i + 1]]
    return total

def dfs(start, goal):
    stack = [(start, [start])]
    visited = {start}
    expanded = 0

    while stack:
        current, path = stack.pop()
        expanded += 1

        if current == goal:
            return path, expanded

        for next_city in graph[current]:
            if next_city not in visited:
                visited.add(next_city)
                stack.append((next_city, path + [next_city]))

    return None, expanded

bfs_path, bfs_expanded = bfs("Arad", "Bucuresti")
dfs_path, dfs_expanded = dfs("Arad", "Bucuresti")

print("BFS")
print("Path:", " -> ".join(bfs_path))
print("Cost:", cost(bfs_path))
print("Expanded nodes:", bfs_expanded)

print()

print("DFS")
print("Path:", " -> ".join(dfs_path))
print("Cost:", cost(dfs_path))
print("Expanded nodes:", dfs_expanded)




















