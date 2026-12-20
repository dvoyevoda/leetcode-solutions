class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        # spell * potion >= success
        # potion >= success / spell
        
        potions.sort()
        ans = []

        for spell in spells:
            left = 0
            right = len(potions) - 1
            miniumum_potion_strength = success / spell

            while left <= right:
                middle = (left + right) // 2

                if potions[middle] >= miniumum_potion_strength:
                    right = middle - 1
                else:
                    left = middle + 1
            
            pair_count = len(potions) - left

            ans.append(pair_count)

        return ans