from collections import Counter

class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        counts = Counter(arr)
        uniques = len(counts)

        freq_list = sorted(counts.values())

        for freq in freq_list:
            if freq <= k:
                k -= freq
                uniques -= 1
            else:
                break
        return uniques
