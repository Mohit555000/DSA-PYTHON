#Brute appraoch 
#https://youtu.be/NUQ5Ob_xUvg
# https://leetcode.com/problems/contiguous-array/
max_length = 0
for i in range(len(nums)):
    count_of_zero = 0
    count_of_one = 0
    for j in range(i, len(nums)):
        if nums[j] == 0:
            count_of_zero += 1
        else:
            count_of_one += 1
        if count_of_zero == count_of_one:
            max_length = max(max_length, j - i + 1)
return max_length

Time complexity = O(n^2)
Space complexity = O(1)

#Optimized appraoch
class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        prefix_sum_first_index={0:-1}
        current_sum=0
        max_length=0
        for i in range(len(nums)):
            if nums[i]==0:
                nums[i]=-1
        for i in range(len(nums)):
            current_sum+=nums[i]

            if current_sum in prefix_sum_first_index:
                last_index=prefix_sum_first_index.get(current_sum)

                max_length=max(max_length,i-last_index)
            else:
                prefix_sum_first_index[current_sum]=i
        return max_length


Time complexity = O(n)
Space complexity = O(n)