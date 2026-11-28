class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = [intervals[0]]

        
        for i in range(1, len(intervals)):
            s1, e1 = res[-1]
            s2, e2 = intervals[i]
            if e1 >= s2:
                res.pop()
                res.append([s1, max(e1, e2)])
            else:
                res.append([s2, e2])
        
        return res