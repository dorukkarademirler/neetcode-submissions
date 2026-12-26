from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = 0
        queue = deque()
        fresh = 0

        for i in range(len(grid)):
            for z in range(len(grid[0])):
                if grid[i][z] == 2:
                    queue.append((i,z))
                if grid[i][z] == 1:
                    fresh += 1

        while queue and fresh > 0:
            for _ in range(len(queue)):    # how many oranges are in this layer?
                row, col = queue.popleft()
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    r, c = row + dr, col + dc
                    if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == 1:
                        grid[r][c] = 2
                        fresh -= 1
                        queue.append((r, c))
            minutes += 1

        if fresh > 0:
            return - 1

        return minutes