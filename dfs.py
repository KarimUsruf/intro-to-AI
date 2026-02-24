from get_neighbors import get_neighbors
def dfs(start, goal, maze):
    stack = [start]
    visited = set([start])
    parent = {start: None}
    nodes_expanded = 0

    while stack:
        node = stack.pop()
        nodes_expanded += 1

        if node == goal:
            break

        for n in get_neighbors(node, maze):
            if n not in visited:
                visited.add(n)
                parent[n] = node
                stack.append(n)

    return parent, nodes_expanded
