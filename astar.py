import heapq
from get_neighbors import get_neighbors
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(start, goal, maze):
    pq = []
    heapq.heappush(pq, (0, start))

    parent = {start: None}
    g = {start: 0}
    nodes_expanded = 0

    while pq:
        _, node = heapq.heappop(pq)
        nodes_expanded += 1

        if node == goal:
            break

        for n in get_neighbors(node, maze):
            new_cost = g[node] + 1
            if n not in g or new_cost < g[n]:
                g[n] = new_cost
                f = new_cost + manhattan(n, goal)
                heapq.heappush(pq, (f, n))
                parent[n] = node

    return parent, nodes_expanded
