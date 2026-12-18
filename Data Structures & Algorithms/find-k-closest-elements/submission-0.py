"""
arr is sorted, we need to find k closest element from x(int)

So dist = abs(x - curr)
We can init a minHeap, append (dist, curr), 

Then while k > 0:
heapq.heappop(minHeap)
append only curr to res
dec k

"""

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        minHeap,res = [], []

        for curr in arr:
            dist = abs(x - curr)
            minHeap.append([dist, curr])

        heapq.heapify(minHeap)

        while k > 0:
            _, pt = heapq.heappop(minHeap)
            res.append(pt)
            k -= 1
        res.sort()
        return res
