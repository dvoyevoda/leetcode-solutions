class Solution:
    def maximizeSweetness(self, sweetness: list[int], k: int) -> int:
        def check(threshold):
            pieces = 0
            running_sum = 0
            for chunk in sweetness:
                running_sum += chunk
                if running_sum >= threshold:
                    pieces += 1
                    running_sum = 0
            return pieces >= (k + 1)

        
        left = min(sweetness)
        right = sum(sweetness) // (k + 1)

        while left <= right:
            middle = (left + right) // 2

            if check(middle):
                left = middle + 1
            else:
                right = middle - 1
        return right