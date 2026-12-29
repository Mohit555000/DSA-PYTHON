# https://leetcode.com/problems/matrix-block-sum/description/


class Solution:
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = self.prefix[row2][col2]
        top = self.prefix[row1 - 1][col2] if row1 > 0 else 0
        left = self.prefix[row2][col1 - 1] if col1 > 0 else 0
        top_left = (
            self.prefix[row1 - 1][col1 - 1] if row1 > 0 and col1 > 0 else 0
        )

        return total - top - left + top_left

    def matrixBlockSum(self, matrix: list[list[int]], k: int) -> list[list[int]]:
        if matrix is None or len(matrix) == 0 or len(matrix[0]) == 0:
            return []

        m = len(matrix)  # Rows
        n = len(matrix[0])  # Columns
        self.prefix = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                top = self.prefix[i - 1][j] if i > 0 else 0
                left = self.prefix[i][j - 1] if j > 0 else 0
                top_left = self.prefix[i - 1][j - 1] if i > 0 and j > 0 else 0
                self.prefix[i][j] = matrix[i][j] + top + left - top_left

        ans = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                left_corner = [max(0, i - k), max(0, j - k)]
                right_corner = [min(m - 1, i + k), min(n - 1, j + k)]
                ans[i][j] = self.sumRegion(
                    left_corner[0], left_corner[1], right_corner[0], right_corner[1]
                )

        return ans


# Time complexity: O(m * n). Building the prefix matrix takes O(m * n),
# and each of the m * n block sums takes O(1).
# Space complexity: O(m * n) auxiliary space for the prefix matrix.
# The output matrix also takes O(m * n) space.
