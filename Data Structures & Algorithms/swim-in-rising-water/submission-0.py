


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        visited = [[False] * n for _ in range(n)]
        min_heap = [(grid[0][0], 0, 0)]  # (max_elevation_so_far, r, c)
        visited[0][0] = True

        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        while min_heap:
            max_elev, r, c = heapq.heappop(min_heap)
            if r == n - 1 and c == n - 1:
                return max_elev

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    heapq.heappush(min_heap, (max(max_elev, grid[nr][nc]), nr, nc))

        return -1