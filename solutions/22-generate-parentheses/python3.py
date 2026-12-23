class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        def backtrack(curr, opened, closed):
            if len(curr) == n * 2:
                ans.append("".join(curr))
                return

            if opened < n:
                curr.append("(")
                backtrack(curr, opened + 1, closed)
                curr.pop()
            if closed < opened:
                curr.append(")")
                backtrack(curr, opened, closed + 1)
                curr.pop()

        
        ans = []
        backtrack([], 0, 0)
        return ans