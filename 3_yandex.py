from collections import deque


def bfs(capacity, source, sink, parent):
    n = len(capacity)
    visited = [False] * n
    queue = deque([source])
    visited[source] = True
    while queue:
        u = queue.popleft()
        for v in range(n):
            if not visited[v] and capacity[u][v] > 0:
                queue.append(v)
                visited[v] = True
                parent[v] = u
                if v == sink:
                    return True
    return False


def edmonds_karp(capacity, source, sink):
    n = len(capacity)
    parent = [-1] * n
    max_flow = 0
    while bfs(capacity, source, sink, parent):
        path_flow = float('Inf')
        s = sink
        while s != source:
            path_flow = min(path_flow, capacity[parent[s]][s])
            s = parent[s]
        v = sink
        while v != source:
            u = parent[v]
            capacity[u][v] -= path_flow
            capacity[v][u] += path_flow
            v = parent[v]
        max_flow += path_flow
    return max_flow


def main():
    with open("in.txt", "r") as f:
        n = int(f.readline())
        capacity = [list(map(int, f.readline().split())) for _ in range(n + 1)]
    source = 0
    sink = n
    result = edmonds_karp(capacity, source, sink)
    with open("out.txt", "w") as f:
        f.write(str(result) + "\n")


if __name__ == "__main__":
    main()
