


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = [False] * n
        min_heap = [(0, 0)]  # (cost, node_index)
        total_cost = 0
        edges_used = 0

        while min_heap and edges_used < n:
            cost, u = heapq.heappop(min_heap)
            if visited[u]:
                continue

            visited[u] = True
            total_cost += cost
            edges_used += 1

            ux, uy = points[u]
            for v in range(n):
                if not visited[v]:
                    vx, vy = points[v]
                    dist = abs(ux - vx) + abs(uy - vy)
                    heapq.heappush(min_heap, (dist, v))

        return total_cost