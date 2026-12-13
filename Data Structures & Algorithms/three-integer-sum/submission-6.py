"""
Select nums i, j and k such that their sum == 0

for brute force, using 3 loops, it will take n^3

So, we can sort the given array, then traverse plus check pair such that for curr ele, check pair such that curr val + pair == 0

eg nums = [-1,0,1,2,-1,-4]
sorted-> nums = [-4, -1, -1, 0, 1, 2]
if nums[i] > 0, and if the val is repeated, we can skip this itr

"""

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i, val in enumerate(nums):
            if val > 0:
                break
            elif i > 0 and val == nums[i - 1]:
                continue # potential duplicate 3 set
            l, r = i + 1, len(nums) - 1
            while l < r:
                threeSum = val + nums[l] + nums[r]
                if threeSum == 0:
                    res.append([val, nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l - 1] and l<r:
                        l += 1
                elif threeSum < 0:
                    # need bigger pair
                    l += 1
                else:
                    r -= 1

        return res