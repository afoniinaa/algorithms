from collections import deque


def is_cyclic(graph, graph_len):
    for start in range(graph_len):
        visited = [False] * graph_len
        queue = deque([(start, -1)])

        while queue:
            node, parent = queue.popleft()
            visited[node] = True
            cycle = [parent + 1, node + 1]

            for neighbor in range(graph_len):
                if graph[node][neighbor] == 1:
                    if not visited[neighbor]:
                        queue.append((neighbor, node))

                    elif neighbor != parent:
                        cycle.append(neighbor + 1)
                        cycle.sort()
                        result = ""

                        for vertex in cycle:
                            result += str(vertex) + " "

                        with open('out.txt', 'w') as file:
                            file.write('N\n' + result)

                        return True

    with open('out.txt', 'w') as file:
        file.write('A')

    return False


def main():
    with open('in.txt', 'r') as file:
        data = file.readlines()

    graph_len = int(data[0])
    graph = []

    for string in data:
        arr = []

        for vertex in string.split():
            arr.append(int(vertex))

        if data[0] != string:
            graph.append(arr)

    is_cyclic(graph, graph_len)


if __name__ == '__main__':
    main()
