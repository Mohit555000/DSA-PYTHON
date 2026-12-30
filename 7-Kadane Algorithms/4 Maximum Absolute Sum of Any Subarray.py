#https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/description/

class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        max_ending_here = 0
        min_ending_here = 0
        best_max = 0
        best_min = 0

        for num in nums:
            max_ending_here = max(num, max_ending_here + num)
            min_ending_here = min(num, min_ending_here + num)

            best_max = max(best_max, max_ending_here)
            best_min = min(best_min, min_ending_here)

        return max(best_max, -best_min)

#why i used kadane's algorithm twice bcz there is a word absolute in the problem statement. we need to consider both the maximum subarray sum and the minimum subarray sum (which could be negative) to find the maximum absolute sum. bcz the absolute value could come from either a large positive sum or a large negative sum, so we need to track both separately. for example abs(8) = 8 and abs(-8) = 8. if we only tracked the maximum subarray sum, we could miss cases where the largest absolute sum comes from a negative subarray sum.