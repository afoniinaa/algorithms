import heapq


def write(path, weight):
    with open('out.txt', "w") as f:
        if not path:
            f.write("N\n")
        else:
            f.write("Y\n")
            f.write(" ".join(str(x + 1) for x in path) + "\n")
            f.write(str(weight))


def read(start_finish):
    with open('out.txt', "r") as f:
        n = int(f.readline().strip())
        adjacency_list = [[] for _ in range(n)]
        for i in range(n):
            line = list(map(int, f.readline().strip().split()))
            while line[-1] != 0:
                line.extend(list(map(int, f.readline().strip().split())))
            for j in range(0, len(line) - 1, 2):
                adjacency_list[i].append((line[j] - 1, line[j + 1]))
        start_finish[0], start_finish[1] = int(f.readline()), int(f.readline())
    return adjacency_list


class Algorithm:
    def __init__(self, num_nodes):
        self.dist = [float("inf")] * num_nodes
        self.prev = [-1] * num_nodes
        self.visited = [False] * num_nodes
        self.graph = [[] for _ in range(num_nodes)]

    def add_edge(self, frm, to, weight):
        self.graph[frm].append((to, weight))

    def find_shortest_path(self, start, end):
        pq = [(0, start)]
        self.dist[start] = 0
        while pq:
            curr_dist, curr_node = heapq.heappop(pq)
            if self.visited[curr_node]:
                continue
            self.visited[curr_node] = True
            for nextNode, weight in self.graph[curr_node]:
                if not self.visited[nextNode] and self.dist[curr_node] + weight < self.dist[nextNode]:
                    self.dist[nextNode] = self.dist[curr_node] + weight
                    self.prev[nextNode] = curr_node
                    heapq.heappush(pq, (self.dist[nextNode], nextNode))
        if self.dist[end] == float("inf"):
            return [], float("inf")
        else:
            max = -1
            curr_node = end
            path = []
            while curr_node != -1:
                path.append(curr_node)
                curr_node = self.prev[curr_node]
                for nextNode, weight in self.graph[curr_node]:
                    if nextNode == path[-1] and weight > max:
                        max = weight
            path.reverse()
            return path, max


def main():
    predecessors = []
    with open('in.txt', 'r') as file:
        number = int(file.readline().strip())
        lines = file.readlines()
        last_two_lines = lines[-2:]
        lines = lines[:-2]
        start = last_two_lines[0].strip()
        end = last_two_lines[1].strip()
        for line in lines:
            predecessors.append(list(map(int, line.strip().split())))
    successors = [[] for _ in range(len(predecessors))]
    for i, pred_list in enumerate(predecessors):
        for j in range(0, len(pred_list), 2):
            successor_vertex = pred_list[j]
            if successor_vertex != 0:
                weight = pred_list[j + 1]
                successors[successor_vertex - 1].extend([i + 1, weight])
    with open('out.txt', 'w') as file:
        file.write(f'{str(number)}\n')
        for i, succ_list in enumerate(successors):
            if len(succ_list) == 0:
                file.write('0\n')
            else:
                res = ''
                for j in succ_list:
                    res += str(j) + ' '
                file.write(f"{res}0\n")
        file.write(f'{str(start)}\n{str(end)}')
    start_finish = [0, 0]
    adjacency_list = read(start_finish)
    dijkstra = Algorithm(len(adjacency_list))
    for k in range(len(adjacency_list)):
        for j in range(len(adjacency_list[k])):
            dijkstra.add_edge(k, adjacency_list[k][j][0], adjacency_list[k][j][1])
    path, weight = dijkstra.find_shortest_path(start_finish[0] - 1, start_finish[1] - 1)
    write(path, weight)


if __name__ == '__main__':
    main()
