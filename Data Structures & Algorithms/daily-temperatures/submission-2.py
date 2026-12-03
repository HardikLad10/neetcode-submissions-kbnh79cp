"""
We want to find no of days until the next {higher} temp is found in temps

Thus here we will maintain a monotonic stack -> append indices of days that are waiting for a higher temp

When higher temp found, calc diff -> i - idx(stack last index) and save it at res[idx] 
This gives us the no of days we have to wait for next higher temp

"""

class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        # Your code goes here
        n = len(temps)
        result = [0] * n
        # We init monotonic stack
        stack = []

        for i in range(n):
            while stack and temps[i] > temps[stack[-1]]:
                idx = stack.pop()
                result[idx] = i - idx            
            stack.append(i)

        return result
        pass