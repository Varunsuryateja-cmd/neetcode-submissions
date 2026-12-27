class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        if not s or s[0] == "0":
            return 0

        next1 = 1  # dp[n]
        next2 = 0  # dp[n + 1] (unused directly, kept for clarity)

        for i in range(n - 1, -1, -1):
            if s[i] == "0":
                curr = 0
            else:
                curr = next1
                if i + 1 < n:
                    two_digit = int(s[i : i + 2])
                    if 10 <= two_digit <= 26:
                        curr += next2

            next2 = next1
            next1 = curr

        return next1