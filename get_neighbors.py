def get_neighbors(position, maze):
    rows = len(maze)
    columns = len(maze[0])
    x, y = position

    moves = [(1,0), (-1,0), (0,1), (0,-1)]
    result = []

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < rows and 0 <= ny < columns:
            if maze[nx][ny] != 1:
                result.append((nx, ny))

    return result
