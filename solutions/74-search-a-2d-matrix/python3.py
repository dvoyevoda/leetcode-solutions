class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1

        while left <= right:
            middle = (left + right) // 2

            row = middle // n
            col = middle % n

            num = matrix[row][col]

            if num == target:
                return True
            elif num < target:
                left = middle + 1
            elif num > target:
                right = middle - 1
            
        return False

