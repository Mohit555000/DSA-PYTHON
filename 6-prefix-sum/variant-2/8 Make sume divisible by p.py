#https://leetcode.com/problems/make-sum-divisible-by-p/description/

class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        r = sum(nums)%p
        if r==0:
            return 0
        remainder_last_indes={0:-1}
        current_prefix_sum=0
        min_length=len(nums)
        for i in range(len(nums)):
            current_prefix_sum+=nums[i]
            remainder=current_prefix_sum%p
            needed=(remainder-r)%p
            if needed in remainder_last_indes:
                min_length=min(min_length,i-remainder_last_indes[needed])
            remainder_last_indes[remainder] =i
        return -1 if min_length == len(nums) else min_length

# Time complexity = O(n) where n is the number of elements in nums
# Space complexity = O(min(n, p)) for the stored prefix sum remainders
