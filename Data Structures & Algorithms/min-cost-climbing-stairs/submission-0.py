from typing import List


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        # dp[i] represents min cost to reach the top starting from index i
        prev1, prev2 = 0, 0  # represents dp[i + 1], dp[i + 2]

        for i in range(n - 1, -1, -1):
            curr = cost[i] + min(prev1, prev2)
            prev2 = prev1
            prev1 = curr

        return min(prev1, prev2)