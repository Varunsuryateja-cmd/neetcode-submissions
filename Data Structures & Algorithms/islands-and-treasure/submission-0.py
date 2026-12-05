


class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return

        rows, cols = len(grid), len(grid[0])
        queue = deque()

        # 1. Seed the queue with all treasure chests (distance 0)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r, c))

        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        # 2. Expand outward wave by wave
        while queue:
            r, c = queue.popleft()
            next_dist = grid[r][c] + 1

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                # Only unvisited land cells have value 2147483647 (INF)
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2147483647:
                    grid[nr][nc] = next_dist
                    queue.append((nr, nc))