
class Solution:
    def minStepsToTarget(self, grid, target):

        m = len(grid)
        n = len(grid[0])

        directions = [
            (-1, 0, 1),
            (0, 1, 2),
            (1, 0, 4),
            (0, -1, 8)
        ]

        visited = []

        for i in range(m):
            row = []
            for j in range(n):
                row.append(False)
            visited.append(row)

        queue = []

        # Find starting cells
        for i in range(m):
            for j in range(n):

                value = grid[i][j]

                if i == 0 and value & 1:
                    queue.append((i, j, 1))
                    visited[i][j] = True

                if j == n - 1 and value & 2:
                    if not visited[i][j]:
                        queue.append((i, j, 1))
                        visited[i][j] = True

                if i == m - 1 and value & 4:
                    if not visited[i][j]:
                        queue.append((i, j, 1))
                        visited[i][j] = True

                if j == 0 and value & 8:
                    if not visited[i][j]:
                        queue.append((i, j, 1))
                        visited[i][j] = True

        # BFS
        front = 0

        while front < len(queue):

            r, c, steps = queue[front]
            front += 1

            if r == target[0] and c == target[1]:
                return steps

            for dr, dc, bit in directions:

                nr = r + dr
                nc = c + dc

                if 0 <= nr < m and 0 <= nc < n:

                    if not visited[nr][nc] and grid[r][c] & bit:

                        visited[nr][nc] = True
                        queue.append((nr, nc, steps + 1))

        return -1
