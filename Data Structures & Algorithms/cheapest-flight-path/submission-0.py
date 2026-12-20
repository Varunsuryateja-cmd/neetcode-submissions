from typing import List


class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        INF = float("inf")
        prices = [INF] * n
        prices[src] = 0

        for _ in range(k + 1):
            temp = prices.copy()
            updated = False

            for u, v, cost in flights:
                if prices[u] != INF and prices[u] + cost < temp[v]:
                    temp[v] = prices[u] + cost
                    updated = True

            prices = temp
            if not updated:
                break

        return -1 if prices[dst] == INF else int(prices[dst])