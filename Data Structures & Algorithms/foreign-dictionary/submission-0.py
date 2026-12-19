from typing import List


class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {ch: set() for word in words for ch in word}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                return ""
            for j in range(min_len):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        visit = {}  # False: in current DFS path, True: visited & safe
        res = []

        def dfs(ch: str) -> bool:
            if ch in visit:
                return visit[ch]

            visit[ch] = False
            for nxt in adj[ch]:
                if not dfs(nxt):
                    return False

            visit[ch] = True
            res.append(ch)
            return True

        for ch in adj:
            if ch not in visit:
                if not dfs(ch):
                    return ""

        res.reverse()
        return "".join(res)