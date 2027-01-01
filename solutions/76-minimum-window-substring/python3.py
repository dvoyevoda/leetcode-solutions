class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_counts = Counter(t)
        s_counts = defaultdict(int)
        requirement_count = 0
        ans = ""

        left = right = 0

        while right < len(s):
            s_counts[s[right]] += 1

            if s_counts[s[right]] == t_counts[s[right]]:
                requirement_count += 1

            while requirement_count == len(t_counts):
                current = s[left:right + 1]
                if not ans or len(current) < len(ans):
                    ans = current
      
                s_counts[s[left]] -= 1
                if s_counts[s[left]] < t_counts[s[left]]:
                    requirement_count -= 1
                left += 1
            
            right += 1

        return ans

