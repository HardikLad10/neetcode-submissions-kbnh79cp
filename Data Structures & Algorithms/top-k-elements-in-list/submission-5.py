"""
Lets take this nums = [1,2,2,3,3], k = 2
our res = [3,2]

We return vals which have the most occurance -> count that is a dict/hashMap

so we will get count = {1:1, 2: 2, 3: 2} 

Now to identify freq, if we had an array where idx is the freq and array[idx] is the val with that freq, 
theoretically we can return the k vals based on most freq.

For this we need a freq array of max size len(nums)
"""

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        # first we will save count of each val
        for num in nums:
            count[num] = 1 + count.get(num, 0) # -> update if num exists, or just 1

        freq = [[] for _ in range(len(nums) + 1)] # additional 1 for 0 freq(0 index array)
        res = []
        for val, occr in count.items():
            freq[occr].append(val) # updated val and not replace in place

        for n in range(len(freq) - 1, 0, -1):
            for num in freq[n]:
                res.append(num)
                if len(res) == k:
                    return res


        
        