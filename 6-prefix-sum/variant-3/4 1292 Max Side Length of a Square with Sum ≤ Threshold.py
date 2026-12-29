# https://leetcode.com/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/description/


# Brute force approach (with prefix sums)
class BruteForceSolution:
    def maxSideLength(self, mat: list[list[int]], threshold: int) -> int:
        m = len(mat)
        n = len(mat[0])

        prefix = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                top = prefix[i - 1][j] if i > 0 else 0
                left = prefix[i][j - 1] if j > 0 else 0
                top_left = prefix[i - 1][j - 1] if i > 0 and j > 0 else 0
                prefix[i][j] = mat[i][j] + top + left - top_left

        best = 0
        for r1 in range(m):
            for c1 in range(n):
                for r2 in range(r1, m):
                    for c2 in range(c1, n):
                        if r2 - r1 == c2 - c1:
                            total = prefix[r2][c2]
                            left = prefix[r2][c1 - 1] if c1 > 0 else 0
                            top = prefix[r1 - 1][c2] if r1 > 0 else 0
                            top_left = (
                                prefix[r1 - 1][c1 - 1]
                                if r1 > 0 and c1 > 0 else 0
                            )

                            square_sum = total - left - top + top_left
                            if square_sum <= threshold:
                                best = max(best, r2 - r1 + 1)
        return best


# Time complexity: O(m^2 * n^2). Building the prefix matrix takes O(m * n),
# then the four nested loops enumerate all rectangles, checking which are squares.
# Each square sum query takes O(1).
# Space complexity: O(m * n) for the prefix matrix.


# Optimized approach (prefix sums + binary search)
class Solution:
    def maxSideLength(self, mat: list[list[int]], threshold: int) -> int:
        m = len(mat)
        n = len(mat[0])

        prefix = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                top = prefix[i - 1][j] if i > 0 else 0
                left = prefix[i][j - 1] if j > 0 else 0
                top_left = prefix[i - 1][j - 1] if i > 0 and j > 0 else 0
                prefix[i][j] = mat[i][j] + top + left - top_left

        def square_sum(r1, c1, r2, c2):
            total = prefix[r2][c2]
            top = prefix[r1 - 1][c2] if r1 > 0 else 0
            left = prefix[r2][c1 - 1] if c1 > 0 else 0
            top_left = prefix[r1 - 1][c1 - 1] if r1 > 0 and c1 > 0 else 0
            return total - left - top + top_left

        def side_fits(s):
            for i in range(m - s + 1):
                for j in range(n - s + 1):
                    if square_sum(i, j, i + s - 1, j + s - 1) <= threshold:
                        return True
            return False

        # Nonnegative matrix values make feasibility monotonic in side length.
        low = 0
        high = min(m, n)
        while low < high:
            mid = (low + high + 1) // 2
            if side_fits(mid):
                low = mid
            else:
                high = mid - 1
        return low


# Time complexity: O(m * n * log(min(m, n) + 1)). Prefix construction takes
# O(m * n); each binary search step checks at most O(m * n) square positions.
# The +1 keeps the bound valid when the smaller dimension is 1.
# Space complexity: O(m * n) for the prefix matrix.
