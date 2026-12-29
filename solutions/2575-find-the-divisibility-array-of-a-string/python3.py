class Solution:
    def divisibilityArray(self, word: str, m: int) -> List[int]:
        ans = []
        prefix = 0

        for num in word:
            prefix = (prefix * 10 + int(num)) % m
            if prefix == 0:
                ans.append(1)
            else:
                ans.append(0)

        return ans