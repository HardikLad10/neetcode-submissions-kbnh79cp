"""

"""

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def time_taken(rate):
            time = 0

            for i in range(len(piles)):
                # calc ceiling val of time taken for curr pile and append in total time
                time += (piles[i] + rate - 1) // rate

            return time

        # now to check the min rate just right enough for Koko

        l, r = 1, max(piles)

        while l < r:
            mid = (l + r) // 2
            # check curr mid and pass on as rate for our fn

            if time_taken(mid) > h:
                # too slow
                l = mid + 1
            else:
                r = mid # satisfies our logic

            """
            So mid will always satisfy our logic, but we need the min rate that satisfies h
            """
        
        return l
