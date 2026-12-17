"""
Erase Overlaps -> [1,2] and [2,3] do not overlap in this case

Lets take interview scheduling for example -> lets take [1,3] and [1,10] for example.
Its better to remove [1,10] in this case because we need more free slots.

Also given that intervals not sorted. So from above logic its better to sort intervals with their end time not start time. Because we need to prioritize intervals that end earlier here, to find anomalies

Since we just return int, we dont need a res array, and can do this in O(1) SC and O(nlogn) TC -> sort

The main check is as follows
if currI[0] >= prevEnd, it passes, update prevEnd
else -> remove

eg i.sort =[[1,3],[4,6],[7,9],[1,10]]
                Y, Y, Y, N

eg 2 i.sort = [[1,2],[2,4],[1,4]]

"""

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # edge case
        if not intervals:
            return 0
        
        intervals.sort(key= lambda x: x[1])
        cnt,prevEnd = 0, intervals[0][1]

        for i in range(1, len(intervals)):
            if intervals[i][0] >= prevEnd:
                prevEnd = intervals[i][1] # only update when legible, else it stays the same
            else:
                cnt += 1 

        return cnt
                
        
