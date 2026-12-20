class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        n = len(arr)
        target = n / 2
        ans = 0
        counts = Counter(arr)

        for count in sorted(counts.values(), reverse = True):
            n -= count
            ans += 1
            if n <= target:
                return ans
