"""
We need to implement all basic stack operations, with a caveat -> getMin should return the min Value in the curr stack

We could heapify the stack in a minHeap and return stack[0], but heapify is O(n)

So for maintaining a minimum of all vals, we can use the min fn like this for pushing in the stack ->
self.stack.append([val, min(val, stack[-1] if stack else val)])

Basically maintain a 2d pair for curr val and curr min, so both are in sync and we wont need 2 seperate stack in this way

Similarly, pop would be very easy since it will pop the top, and also make sure the min is updated with the last min after pop because of the 2d pair -> self.stack.pop()

for top, we simply do self.stack[-1][0]
for getMin, we do self.stack[-1][1]


DR 1: ["MinStack", "push", 1, "push", 2, "push", 0, "getMin", "pop", "top", "getMin"]
        null        ;[1,1], return null ;  [2,1], return null,  
"""

class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append([val, min(val, self.stack[-1][1] if self.stack else val)])

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1] 
