class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        intervals.sort()

        latest = 0

        for interval in intervals:
            if interval[0] < latest:
                return False
            latest = interval[1]

        return True
