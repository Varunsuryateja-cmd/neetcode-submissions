from collections import defaultdict, deque
from typing import List


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0

        # Build wildcard pattern -> list of matching words
        neighbors = defaultdict(list)
        word_len = len(beginWord)
        for word in word_set:
            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1 :]
                neighbors[pattern].append(word)

        queue = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:
            current_word, length = queue.popleft()
            if current_word == endWord:
                return length

            for i in range(word_len):
                pattern = current_word[:i] + "*" + current_word[i + 1 :]
                for nxt in neighbors[pattern]:
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, length + 1))

        return 0