import random
import time

reps = 0
n = int(input("Enter n: "))
shilnist = int(input("Enter density in %: "))
p = shilnist / 100
filename = "hamilton_results.txt"

def random_edges(n, p):
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < p:
                edges.append((u, v))
    return edges

def edges_to_matrix(n, edges):
    matrix = [[0] * n for _ in range(n)]
    for u, v in edges:
        matrix[u][v] = 1
        matrix[v][u] = 1
    return matrix

def from_m_to_l(matrix):
    n = len(matrix)
    m_l = {i: [] for i in range(n)}
    for i in range(n):
        for j in range(n):
            if matrix[i][j]:
                m_l[i].append(j)
    return m_l

def edges_to_list(n, edges):
    adj_list = {i: [] for i in range(n)}
    for u, v in edges:
        adj_list[u].append(v)
        adj_list[v].append(u)
    return adj_list

def from_l_to_m(adj_list):
    n = len(adj_list)
    l_m = [[0] * n for _ in range(n)]
    for u in adj_list:
        for v in adj_list[u]:
            l_m[u][v] = 1
    return l_m

def has_hamiltonian_cycle_matrix(matrix):
    n = len(matrix)
    degree = [sum(row) for row in matrix]
    if min(degree) < 2:
        return False, []
    visited = [False] * n
    stack = [0]
    visited[0] = True
    while stack:
        v = stack.pop()
        for u in range(n):
            if matrix[v][u] and not visited[u]:
                visited[u] = True
                stack.append(u)
    if not all(visited):
        return False, []
    order = sorted(range(n), key=lambda x: degree[x])
    path = [order[0]]
    used = set(path)
    def backtrack():
        if len(path) == n:
            return matrix[path[-1]][path[0]] == 1
        current = path[-1]
        neighbors = [
            v for v in order
            if matrix[current][v] == 1 and v not in used
        ]
        for v in neighbors:
            used.add(v)
            path.append(v)
            if backtrack():
                return True
            path.pop()
            used.remove(v)
        return False
    if backtrack():
        return True, path + [path[0]]
    return False, []

def has_hamiltonian_cycle_list(adj_list):
    if min(len(adj_list[v]) for v in adj_list) < 2:
        return False, []
    visited = set()
    stack = [0]
    while stack:
        v = stack.pop()
        if v not in visited:
            visited.add(v)
            stack.extend(adj_list[v])
    if len(visited) != n:
        return False, []
    order = sorted(adj_list, key=lambda x: len(adj_list[x]))
    path = [order[0]]
    used = set(path)
    def backtrack():
        if len(path) == n:
            return path[0] in adj_list[path[-1]]
        current = path[-1]
        neighbors = [
            v for v in adj_list[current]
            if v not in used
        ]
        neighbors.sort(key=lambda x: len(adj_list[x]))
        for v in neighbors:
            used.add(v)
            path.append(v)
            if backtrack():
                return True
            path.pop()
            used.remove(v)
        return False
    if backtrack():
        return True, path + [path[0]]
    return False, []

while reps < 20:
    edges = random_edges(n, p)

    matrix = edges_to_matrix(n, edges)
    m_l = from_m_to_l(matrix)
    adj_list = edges_to_list(n, edges)
    l_m = from_l_to_m(adj_list)

    start_matrix = time.time()
    found_matrix, _ = has_hamiltonian_cycle_matrix(matrix)
    end_matrix = time.time()

    start_list = time.time()
    found_list, _ = has_hamiltonian_cycle_list(adj_list)
    end_list = time.time()
    cycle=has_hamiltonian_cycle_list(adj_list)

    result_list = [
        n,
        shilnist,
        f"{end_matrix - start_matrix:.6f}",
        f"{end_list - start_list:.6f}",
        cycle
    ]
    with open(filename, "a", encoding="utf-8") as f:
        f.write(str(result_list) + "\n")
    print(f"Test {reps+1}: {result_list}")
    reps += 1