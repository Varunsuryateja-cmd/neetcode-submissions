class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses: List[int]) -> int:
            prev2 = 0  # dp[i - 2]
            prev1 = 0  # dp[i - 1]
            for money in houses:
                curr = max(prev1, prev2 + money)
                prev2 = prev1
                prev1 = curr
            return prev1

        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))