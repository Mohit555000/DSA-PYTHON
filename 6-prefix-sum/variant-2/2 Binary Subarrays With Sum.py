#https://leetcode.com/problems/binary-subarrays-with-sum/

#appraoach 1 brute force approach

class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        total=0
        for i in range(len(nums)):
            sum=0
            for j in range(i,len(nums)):
                sum+=nums[j]
                if sum==goal:
                    total+=1
        return total

# Time complexity = O(n^2)
# SPace complexity = O(1)

#appraoch 2 optimised approach using hashmap
class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:

        prefix_sum_frequency={0:1}
        current_prefix_sum=0
        subarrays_found=0
        for num in nums:
            current_prefix_sum+=num
            needed_prefix_sum=current_prefix_sum-goal
            subarrays_found+=prefix_sum_frequency.get(needed_prefix_sum,0)
            prefix_sum_frequency[current_prefix_sum]=prefix_sum_frequency.get(current_prefix_sum,0)+1
        return subarrays_found


# Time complexity = O(n)
# Space complexity = O(n)

