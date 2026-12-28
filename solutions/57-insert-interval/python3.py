class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        if not intervals:
            return [newInterval]
        ans = []
        added = False

        for start, end in intervals:
            if end >= newInterval[0] and not added:
                if start > newInterval[1]:
                    ans.append(newInterval)
                    added = True
                else:
                    ans.append([min(start, newInterval[0]), max(end, newInterval[1])])
                    added = True
                    continue

            if ans and start <= ans[-1][1]:
                ans[-1][1] = max(ans[-1][1], end)
            else:
                ans.append([start, end])

        if not added:
            ans.append(newInterval)

        return ans