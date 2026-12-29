# https://leetcode.com/problems/maximum-subarray/
# Time complexity: O(n) - traverse the array once.
# Auxiliary space complexity: O(1) - use a constant number of variables.


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        local_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):
            local_sum = max(nums[i], nums[i] + local_sum)
            max_sum = max(max_sum, local_sum)

        return max_sum
