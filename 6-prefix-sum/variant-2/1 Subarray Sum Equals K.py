#https://leetcode.com/problems/subarray-sum-equals-k/description/

#approach 1 brute force approach

count = 0
for i in range(len(nums)):
    total = 0
    for j in range(i, len(nums)):
        total += nums[j]
        if total == k:
            count += 1
return count

#Time complexity: O(n^2)
#Space complexity: O(1)

#approach2 Optimised approach using hashmap
prefix_sum_frequency = {0: 1}
current_prefix_sum = 0
subarrays_found = 0
for num in nums:
    current_prefix_sum += num
    needed_prefix = current_prefix_sum - k
    subarrays_found += prefix_sum_frequency.get(needed_prefix, 0)
    prefix_sum_frequency[current_prefix_sum] = prefix_sum_frequency.get(current_prefix_sum, 0) + 1
return subarrays_found

#Time complexity: O(n)
#Space complexity: O(n)