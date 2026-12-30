# Maze: shortest path with BFS

from collections import deque


def shortest_path(maze, start, end):
    queue = deque([start])
    came_from = {start: None}

    while len(queue) > 0:
        cell = queue.popleft()

        if cell == end:
            # walk back from the exit to the start
            path = []
            while cell is not None:
                path.append(cell)
                cell = came_from[cell]
            path.reverse()
            return path

        r, c = cell
        for nr, nc in [(r+1, c), (r-1, c), (r, c+1), (r, c-1)]:
            inside = 0 <= nr < len(maze) and 0 <= nc < len(maze[0])
            if inside and maze[nr][nc] == 0 and (nr, nc) not in came_from:
                came_from[(nr, nc)] = cell
                queue.append((nr, nc))

    return []


# ---- example ----

if __name__ == "__main__":
    maze = [
        [0, 0, 0, 1, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0],
    ]
    path = shortest_path(maze, (0, 0), (4, 4))

    for r in range(len(maze)):
        line = ""
        for c in range(len(maze[0])):
            if (r, c) in path:
                line += "* "
            elif maze[r][c] == 1:
                line += "# "
            else:
                line += ". "
        print(line.strip())

    print("steps:", len(path) - 1)
