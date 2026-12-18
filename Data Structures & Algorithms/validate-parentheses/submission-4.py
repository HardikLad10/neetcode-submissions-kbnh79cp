"""
String that consists of braces only! 

The general idea is - open with any brace, but close has to be with the *most recent open*

The naive approach I am thinking off is to check len(s) first, if its odd, return false

Then check if first and last braces are of same kind, and then check inward!


A better and well rounded approach is, if we maintain a hashMap of braces where hM: {")":"(", ....}

This way, we can keep on adding opening braces in the stack, if the first closing does not match the opening if the top of stack, we return false

DR 1: s = "[(])" -> false

DR 2: s = "}" -> false -> brace is in brace match but stack is empty, so inner if gets skipped, returns False
since no valid opening present!!!!

DR 3: '['
        

"""

class Solution:
    def isValid(self, s: str) -> bool:
        braceMatch = {')':'(', '}':'{', ']':'['}
        stack = []
        for brace in s:
            # check if curr is a closing brace
            if brace in braceMatch:
                # check if curr closing matches last open from top of stack
                if stack and stack[-1] == braceMatch[brace]:
                    stack.pop()
                # closing does not match open
                else:
                    return False
            # if its open brace, just push to stack
            else:
                stack.append(brace)

        return True if len(stack) == 0 else False