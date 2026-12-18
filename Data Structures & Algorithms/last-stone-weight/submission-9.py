"""
We can use maxHeap to manage 2 biggest stones, then crash them. We will need to heapify our input array
like -> stones = [-s for s in stones] 

Then we heapify stones -> O(n)
After heapify, stones becomes a maxHeap

while len(stones) > 0:
calc first and second
Crash logic
if first == second: do nothing
else: heapq.heappush(stones, first - second)

return abs(maxHeap[0]) if not None else 0

DR1:
stones = [2,3,6,2,4] -> [1]

DR 2:
stones = [1,2]: [2,1]
1st -> pop 1 and 2, push 1, 
2nd pass, skip while loop

return 1
"""

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]

        heapq.heapify(stones)

        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)

            if first != second:
                heapq.heappush(stones, (first - second))

        if not stones:
            return 0

        return abs(stones[0])