"""
Overlap -> [1,2] and [2,3] is an overlap here. 

So simply inserting newI in intervals, and then sorting with key -> might have overlaps
Also the TC would be nlogn

So for our case, intervals is already sorted, and our result must contain non overlaps and the newI as well, in same sorted format.

So we can append all intervals before newI -> intervals[i][1] < newI[0]
Check for next overlapping -> *All* intervals where int[i][0] <= newI[1] -> update newI in place with these
append newI in res
Finally append rest of the intervals -> intervals[i][0] > newIntervals[1]

DR
eg intervals = [[1,2],[3,5],[9,10]], newInterval = [6,7]
-> we first append [1,2] and [3, 5] to res
then check for overlaps no overlaps -> update res
"""


class Solution:
    def insert(self, intervals: List[List[int]], newI: List[int]) -> List[List[int]]:
        # init res array and cnt
        res, i = [], 0
        n = len(intervals)
        
        # phase 1
        while i < n and intervals[i][1] < newI[0]:
            res.append(intervals[i])
            i += 1

        # Phase 2: check for overlaps, then strict append newI to res
        while i < n and intervals[i][0] <= newI[1]:
            newI[0] = min(intervals[i][0], newI[0])
            newI[1] = max(intervals[i][1], newI[1])
            i += 1
        
        res.append(newI)

        # Phase3: append rest (i to n)
        for j in range(i, n):
            res.append(intervals[j])

        return res

            