"""
For asteroids -> i is the space(relative)
asteroids[i] -> mass of curr asteroid
if asteroids[i] < 0, it moves left, if asteroids[i] > 0, it moves right

return asteroids[] -> post collision

[2, 3, -4] -> 
"""

class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for asteroid in asteroids:
            while stack and asteroid < 0 and stack[-1] > 0:
                diff = asteroid + stack[-1]
                if diff < 0:
                    stack.pop()
                elif diff > 0:
                    #incoming dies
                    asteroid = 0
                else:
                    # both vals eq
                    asteroid = 0
                    stack.pop()

            if asteroid != 0:
                stack.append(asteroid)

        return stack                
