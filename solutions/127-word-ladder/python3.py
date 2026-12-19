class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordVariations = defaultdict(list)

        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + '*' + word[i+1:]
                wordVariations[pattern].append(word)

        queue = deque([(beginWord, 1)])
        seen = {beginWord}

        while queue:
            curr, steps = queue.popleft()

            if curr == endWord:
                return steps
            
            patterns = []
            for i in range(len(curr)):
                patterns.append(curr[:i] + '*' + curr[i+1:])
            
            for pattern in patterns:
                for word in wordVariations[pattern]:
                    if word not in seen:
                        seen.add(word)
                        queue.append((word, steps + 1))
        return 0