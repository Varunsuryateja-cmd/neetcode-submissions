class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1, rob2 = 0, 0

        for num in nums:
            new_rob = max(rob2, num + rob1)
            rob1 = rob2
            rob2 = new_rob

        return rob2