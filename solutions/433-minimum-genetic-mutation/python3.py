class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        def neighbors(node):
            ans = []
            for i in range(8):
                char = node[i]
                char_choices = set(['A','C','G','T'])
                char_choices.discard(char)

                for change in char_choices:
                    mutation = node[:i] + change + node[i + 1:]
                    if mutation in bank:
                        ans.append(mutation)
            
            return ans
        
        queue = deque([(startGene, 0)])
        seen = {startGene}

        while queue:
            node, steps = queue.popleft()
            if node == endGene:
                return steps
            
            for neighbor in neighbors(node):
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append((neighbor, steps + 1))
        return -1