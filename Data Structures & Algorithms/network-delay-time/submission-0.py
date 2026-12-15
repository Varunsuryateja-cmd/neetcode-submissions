


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        # Shortest time to reach each node from k
        dist = {node: float("inf") for node in range(1, n + 1)}
        dist[k] = 0

        # Min-heap stores (time_elapsed, current_node)
        min_heap = [(0, k)]

        while min_heap:
            curr_time, u = heapq.heappop(min_heap)

            if curr_time > dist[u]:
                continue

            for v, weight in graph[u]:
                new_time = curr_time + weight
                if new_time < dist[v]:
                    dist[v] = new_time
                    heapq.heappush(min_heap, (new_time, v))

        max_delay = max(dist.values())
        return -1 if max_delay == float("inf") else max_delay