#https://leetcode.com/problems/maximum-product-subarray/description/

#Brute Force approach

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        best=nums[0]
        for i in range(len(nums)):
            local_max=1
            for j in range(i,len(nums)):
                local_max=local_max*nums[j]
                best=max(best,local_max)
        return best
        # The brute force approach has a time complexity of O(n^2) because it considers all possible subarrays and calculates their products.

#Optimal Approach