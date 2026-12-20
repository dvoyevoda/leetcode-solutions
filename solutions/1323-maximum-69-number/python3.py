class Solution:
    def maximum69Number (self, num: int) -> int:
        stringNum = str(num)
        maxNum = num

        for i in range(len(stringNum)):
            newNum = stringNum[:i] + "9" + stringNum[i + 1:]
            maxNum = max(maxNum, int(newNum))

        return maxNum