"""
area = width(r-l) * min(nums[l], nums[r])

return maxArea, so we return after parsing all, we shift pointers based on height comparison

eg heights = [1, 2, 4, 1] -> 2
heights = [3, 3, 3] ->
"""

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        l, r = 0, len(heights) - 1

        while l<r:
            localArea = (r-l) * min(heights[l], heights[r])
            maxArea = max(maxArea, localArea)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1

        return maxArea
            

        