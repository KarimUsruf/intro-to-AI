def build_path(parent, goal):
    if goal not in parent:
        return None
    path = []
    cur = goal
    while cur:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]
