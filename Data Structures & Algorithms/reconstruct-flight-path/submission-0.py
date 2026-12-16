

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(list)
        for src, dst in tickets:
            adj[src].append(dst)

        # Sort in reverse so pop() always yields the lexicographically smallest airport in O(1)
        for src in adj:
            adj[src].sort(reverse=True)

        route: List[str] = []

        def dfs(airport: str) -> None:
            while adj[airport]:
                next_airport = adj[airport].pop()
                dfs(next_airport)
            route.append(airport)

        dfs("JFK")
        return route[::-1]