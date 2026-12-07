#https://leetcode.com/problems/count-number-of-nice-subarrays/description/

#Brute frorce appraoach

class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        total=0
        for i in range(len(nums)):
            odd_count=0
            for j in range(i,len(nums)):
                if nums[j]%2==1:
                    odd_count+=1
                if odd_count==k:
                    total+=1
        return total

#Time complexity = O(n^2)
#Space complexity = O(1)


