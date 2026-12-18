"""
Origin is (0,0), points([[x1, y1][x2, y2]])

return -> array of k points CLOSEST to origin(0,0)
how? -> we can use euclidean dist formula for 2d plane here dist =sqrt((x2-x1)^2 + (y2-y1)^2), we can use distsq as well, since it does not affect end res

We run a for loop - for x,y in points
Since ref is always origin with each pt, we can calc dist = x**2 + y**2
Then save it in our minheap as .append[dist, x, y]

Then heapify our minHeap -> O(n)

Finally run while loop on while k > 0: -> dist, x, y = heapq.heappop(minheap) #closest dist
res.append[x,y] -> since we only need co ordinates
Then dec k

DR 1:
points = [[0,2],[2,0],[2,2]], k = 2 -> res [[]]
minHeap = [[4,0,2][4,2,0][8,2,2]]
k = 2 > 0 -> 0,2 appended ; now k = 1 > 0 -> 2,0 appended

Also given answer bound to be unique, so points are also unique(assumption)

"""

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Init minHeap, len(points) >=1, so not edge case here
        minHeap = []

        # Append distances -> O(n)
        for x, y in points:
            dist = x**2 + y**2
            minHeap.append([dist, x, y])
        
        # Heapify minHeap
        heapq.heapify(minHeap)
        # init res array[[][]]
        res = []

        while k > 0:
            dist, x, y = heapq.heappop(minHeap) # shortest dist
            res.append([x,y])
            k -= 1

        return res