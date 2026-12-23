"""
m*n matrix, we need to return true if target present. 

Rows are sorted in non decreasing -> matrix[r][col] <= matrix[r][col + 1]
First idea that comes is to flatten the matrix, then to min search. But the only problem is, it searches all rows! -> so it gives us tc in O(log(m*n))

Since we know this condt: "The first integer of every row is greater than the last integer of the previous row" -> we can search for the row which may contain our target

To search the row, we need top and bottom ptrs -> Top = 0, bottom = ROWS - 1 -> ROWS = len(matrix) #visualize
COLS = len(matrix[0]) #visualize again
We check while top <=bottom:
We search for mid row, then check if our target is greater than last val in curr row matrix[row][-1] -> shift top = row+1
else if our val is <  first val is curr row matrix[row][0] -> shift bottom = row - 1
else: break!
Then check if val does not exist, no need to do 2nd bin search -> if top > bottom: return False

Then do the standard bin search on the row that may have our target -> 

DR 1 input 1 from problem(target: 10):  row = 1, while loop breaks keeps row = 1, 
2nd bin search ->

"""

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])
        top, bottom = 0, ROWS - 1 
        # 1st bin search -> search for row
        while top <= bottom:
            row = (top + bottom) // 2
            if target > matrix[row][-1]:
                top = row + 1
            elif target < matrix[row][0]: 
                bottom = row - 1
            else:
                break

        if top > bottom:
            return False

        # 2nd bin search -> search target in row
        row = (top + bottom) // 2
        l, r = 0, COLS - 1
        
        while l <= r:
            mid = (l + r) // 2
            if target > matrix[row][mid]:
                l = mid + 1
            elif target < matrix[row][mid]:
                r = mid - 1
            else:
                # target found
                return True
        
        return False


        