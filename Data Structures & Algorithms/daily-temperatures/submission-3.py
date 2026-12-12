"""12/10/26
lets say temps = [30, 35, 25, 32]
We said res[i] -> 0, if no higher temp exists
and by the logic given res -> [1, 0, 1, 0]

temps = [22,21,20]
- > res -> [0, 0, 0], stack -> [22, 21, 20]
"""

class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        stack = [] # -> indices of the days still waiting for higher temperatures
        n = len(temps)
        res = [0] * n

        for i in range(n):
            while stack and temps[i] > temps[stack[-1]]:
                idx = stack.pop()
                res[idx] = i - idx
            stack.append(i)

        return res
            