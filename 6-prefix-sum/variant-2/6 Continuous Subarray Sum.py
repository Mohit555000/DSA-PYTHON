#https://leetcode.com/problems/continuous-subarray-sum/description/

#Brute force approach
class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        flag=False
        for i in range(len(nums)):
            local_sum=0
            for j in range(i,len(nums)):
                local_sum+=nums[j]
                if j-i+1>=2 and local_sum%k==0:
                    flag=True
                    return flag
        return flag

#local_sum starts at nums[i], and j starts at i + 1. So every subarray checked has at least 2 elements.

#Slow part: for every i, it re-adds the same numbers.

# Time complexity = O(n^2) where n is the number of elements in nums
# Space complexity = O(1)

#Optimal approach
class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        remainder_first_index={0:-1}
        current_prefix_sum=0
        for i in range(len(nums)):
            current_prefix_sum+=nums[i]
            remainder = current_prefix_sum%k
            if remainder in remainder_first_index:
                if i-remainder_first_index[remainder]>=2:
                    return True
            else:
                remainder_first_index[remainder]=i
        return False

# In this approach, I calculated the prefix sum of the array and then calculated the remainder of the prefix sum when divided by k. I stored the first index of each remainder in a dictionary. If the same remainder is found again and the length of the subarray is greater than or equal to 2, it means that there exists a subarray whose sum is divisible by k. I returned True in that case.
# Time complexity = O(n) where n is the number of elements in nums
# Space complexity = O(k) where k is the number of unique remainders when divided