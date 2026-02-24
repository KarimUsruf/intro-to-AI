from collections import deque
from get_neighbors import get_neighbors
def bfs(start, goal, maze):
    queue = deque([start])
    visited = set([start])
    parent = {start: None}
    nodes_expanded = 0

    while queue:
        node = queue.popleft()
        nodes_expanded += 1

        if node == goal:
            break

        for n in get_neighbors(node, maze):
            if n not in visited:
                visited.add(n)
                parent[n] = node
                queue.append(n)

    return parent, nodes_expanded

