def convert_to_adj_matrix(file):
    N = int(file.readline())
    arr = []
    for i in range(N // 10 + 1):
        line = file.readline().strip().split()
        arr += [int(x) for x in line]
    n = 0
    while arr[n] != N:
        n += 1
    adjacency_matrix = [[float("inf")] * n for _ in range(n)]
    i = 0
    while arr[i] != N:
        begin = arr[i] - 1
        end = arr[i + 1] - 1
        for j in range(begin, end, 2):
            adjacency_matrix[i][arr[j] - 1] = arr[j + 1]
            adjacency_matrix[arr[j] - 1][i] = arr[j + 1]
        i += 1
    return adjacency_matrix


def ypd_algorithm(adjacency_matrix):
    distance = {}
    neighbour = {}
    weight = 0
    adjacency_list = {}
    for i in range(len(adjacency_matrix)):
        adjacency_list[i] = []
    non_absorbed_vertices = set()
    for i in range(len(adjacency_matrix)):
        non_absorbed_vertices.add(i)
    w = 0
    non_absorbed_vertices.remove(w)
    min_spanning_tree = set()
    for v in non_absorbed_vertices:
        neighbour[v] = w
        distance[v] = adjacency_matrix[v][w]
    while len(min_spanning_tree) != len(adjacency_matrix) - 1:
        v = [key for key, value in distance.items() if value == min(distance.values())][0]
        min_spanning_tree.add((v, neighbour[v]))
        non_absorbed_vertices.remove(v)
        distance.pop(v)
        for u in non_absorbed_vertices:
            if distance[u] > adjacency_matrix[u][v]:
                distance[u] = adjacency_matrix[u][v]
                neighbour[u] = v
        weight += adjacency_matrix[v][neighbour[v]]
        adjacency_list[v].append(neighbour[v])
        adjacency_list[neighbour[v]].append(v)
    result = ''
    for i in range(len(adjacency_matrix)):
        adjacency_list[i].sort()
        for v in adjacency_list[i]:
            result += str(v + 1) + ' '
        result += '0\n'
    result += str(weight)
    return result


def main():
    with open('in.txt', 'r') as file:
        adjacency_matrix = convert_to_adj_matrix(file)
        result = ypd_algorithm(adjacency_matrix)
    with open('out.txt', 'w') as file:
        file.write(result)


if __name__ == '__main__':
    main()
