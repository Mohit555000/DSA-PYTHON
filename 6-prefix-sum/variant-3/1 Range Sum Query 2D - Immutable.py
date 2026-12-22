#https://leetcode.com/problems/range-sum-query-2d-immutable/
#https://www.youtube.com/watch?v=_KASQfRHOws
#Brute Force approach
def sumRegion(matrix, row1, col1, row2, col2):
    total = 0
    for r in range(row1, row2 + 1):
        for c in range(col1, col2 + 1):
            total += matrix[r][c]
    return total

# Time complexity = O(n*m) where n is the number of rows and m is the number of columns in the matrix
# Space complexity = O(1)



# Optimized approach

class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        if matrix is None or len(matrix)==0 or len(matrix[0])==0:
            return
        m=len(matrix) #rows
        n=len(matrix[0]) #colns

        self.prefix=[[0]* n for _ in range(m)] 

        for i in range(m):
            for j in range(n):
                top = self.prefix[i-1][j]  if i>0 else 0
                left = self.prefix[i][j-1] if j>0 else 0
                top_left = self.prefix[i-1][j-1] if (i>0 and j>0) else 0

                self.prefix[i][j] = matrix[i][j]+ top + left - top_left
             
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total=self.prefix[row2][col2]
        top=self.prefix[row1-1][col2] if row1>0 else 0
        left=self.prefix[row2][col1-1] if col1>0 else 0
        top_left= self.prefix[row1-1][col1-1] if(row1>0 and col1>0) else 0

        return total-top-left+top_left
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)


#Time complexity for this approach is O(m*n) for making the prefix matrix and O(1) for each individual query

#space complexity = O(m*n) bcz we have created a prefix matrix