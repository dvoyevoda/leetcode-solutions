class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)

        for word in strs:
            sorted_word = "".join(sorted(word))

            groups[sorted_word].append(word)

        ans = []

        for words in groups.values():
            group = []
            for word in words:
                group.append(word)
            ans.append(group)

        return ans