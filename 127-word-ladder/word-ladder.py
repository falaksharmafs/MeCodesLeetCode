class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:

        words = set(wordList)
        if endWord not in words:
            return 0

        que = deque([(beginWord,1)])
        visited = {beginWord}

        while que:
            word,step = que.popleft()
            if word == endWord:
                return step


            for i in range(len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    nxt = word[:i] + ch + word[i+1:]

                    if nxt in words and nxt not in visited:
                        visited.add(nxt)
                        que.append((nxt,step+1))
        return 0

