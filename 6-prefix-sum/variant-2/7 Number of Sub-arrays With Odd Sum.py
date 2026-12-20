#https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/description/

#Brute force approach
class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        count=0
        for i in range(len(arr)):
            local_sum=0
            for j in range(i,len(arr)):
                local_sum+=arr[j]
                if local_sum%2==1:
                    count+=1
        return count

# Time complexity = O(n^2) where n is the number of elements in arr
# Space complexity = O(1)


#Optimized approach
class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        even_count = 1
        odd_count = 0
        current_prefix_sum = 0
        count = 0
        for num in arr:
            current_prefix_sum+=num
            if current_prefix_sum%2 == 0:
                count+=odd_count
                even_count+=1
            else:
                count+=even_count
                odd_count+=1
        return count% (10**9 + 7)

# Time complexity = O(n) where n is the number of elements in arr
# Space complexity = O(1)
