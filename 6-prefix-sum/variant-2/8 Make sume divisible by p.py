#https://leetcode.com/problems/make-sum-divisible-by-p/description/

#Brute force approach
def minSubarray(nums, p):
    n = len(nums)
    total = sum(nums)
    if total % p == 0:
        return 0
    best = n
    for i in range(n):
        removed = 0
        for j in range(i, n):
            removed += nums[j]
            if (total - removed) % p == 0:
                best = min(best, j - i + 1)
    return -1 if best == n else best

# Time complexity = O(n^2) where n is the number of elements in nums
# Space complexity = O(1)


#Optimized approach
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
