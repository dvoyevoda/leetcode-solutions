class Solution:

    def maxArea(self, height: list[int]) -> int:
        def getArea(left, right):
            return min(height[left], height[right]) * (right - left)

        n = len(height)
        left, right = 0, n - 1
        max_area = 0

        while left < right:
            max_area = max(max_area, getArea(left, right))

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area