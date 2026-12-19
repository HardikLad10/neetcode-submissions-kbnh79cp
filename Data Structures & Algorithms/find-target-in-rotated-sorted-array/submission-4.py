"""
Array was originally sorted in asc, now rotated -> there is some pivot point

We do not care about the pivot atp, we need to return idx of target

Brute forcing gives us O(n) -> we need logarithmic

if we find mid = (l + r) // 2, we can introduce cases to understand which part our target exists in

if nums[mid] >= numd[l] -> left subarray sorted, thus we try searching for target there
    if  nums[l] <= target < mid:
        shift r -> r = mid - 1
    else: -> target in right sub array
        shift l = mid + 1
else: -> right sub array sorted or not!
    if nums[mid] <= target < nums[r]: if r-array sorted
        shift l -> l = mid + 1
    else -> right subarray not sorted
        shift r -> r = mid - 1

Our mid will collide with target at some pt, so finally 

return -1 -> target not found

----- 
DR 1 nums = [3,4,5,6,1,2], target = 1 ->

"""

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] >= nums[l]:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1

    





