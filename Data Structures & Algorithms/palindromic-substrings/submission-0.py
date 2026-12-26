class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        n = len(s)

        def expand(l: int, r: int) -> int:
            count = 0
            while l >= 0 and r < n and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
            return count

        for i in range(n):
            res += expand(i, i)      # odd-length palindromes
            res += expand(i, i + 1)  # even-length palindromes

        return res