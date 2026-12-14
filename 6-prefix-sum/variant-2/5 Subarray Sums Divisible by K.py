#https://leetcode.com/problems/subarray-sums-divisible-by-k/
#https://youtu.be/wmn3c1mP0pY?si=EVXlYl07szyK4t1Z
#brute force approach
class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        count=0
        for i in range(len(nums)):
            local_sum=0
            for j in range(i,len(nums)):
                local_sum+=nums[j]
                if local_sum%k==0:
                    count+=1
        return count
#In this approach.i calculated the sum of all subarrays and checked if it is divisible by k or not. If it is divisible then I incremented the count by 1.
# Time complexity = O(n^2) where n is the number of elements in nums
# Space complexity = O(1)


#optimal approach
class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        remainder_frequency={0:1}
        current_prefix_sum=0
        count=0
        for num in nums:
            current_prefix_sum+=num
            remainder=current_prefix_sum%k
            count+=remainder_frequency.get(remainder,0)
            remainder_frequency[remainder]=remainder_frequency.get(remainder,0)+1
        return count

#In this approach, I calculated the prefix sum of the array and then calculated the remainder of the prefix sum when divided by k. I stored the frequency of each remainder in a dictionary. If the same remainder is found again, it means that there exists a subarray whose sum is divisible by k. I incremented the count by the frequency of that remainder.
# Time complexity = O(n) where n is the number of elements in nums
# Space complexity = O(k) where k is the number of unique remainders when divided
