"""
Merge and return non overlapping intervals

Overlap here -> [1,2], [2,4] -> overlap detected, should combine and update with [1,4]

Here we return non-o array. If we think of brute forcing, we still need to sort and there will be 
overlaps

given array not sorted, so sort by start first


For overlaps:
We sort by start
We maintain mergedI, append non-o intervals in mergedI, 
For the check, we check prev appended interval end in mergedI with curr start, if overlap detected,
update end -> because we sorted with start, prev[0] always greater or eq to curr[0], since end time could be lesser than prevmerged, we use max fn

if mergedI[-1][1] >= intervals[i][0]: merged[-1][1] = max(intervals[0][1], mergedI[-1][1])

else: mergedI.append(intervals[i])

DR:
intervals = [[1,3],[1,5],[6,7]] -> mergedI = [[1,5], [6,7]]

intervals = [[1,2],[2,3]] -> mergedI = [[1,2]]
"""

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x:x[0])

        # init o/p array, merged min len is 1
        mergedI = []

        for i in range(len(intervals)):
            if not mergedI or intervals[i][0] > mergedI[-1][1]:
                mergedI.append(intervals[i])
            else:
                mergedI[-1][1] = max(intervals[i][1], mergedI[-1][1])

        return mergedI
