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


# ## 1590. Make Sum Divisible by P
#
# ### Problem in plain words
#
# Remove the **shortest** subarray (not the whole array) so that the sum of what
# is left is divisible by `p`. Return its length, or −1 if impossible.
# If nothing needs removing, return 0.
#
# ### Keywords
#
# - "divisible by p" → remainder trick
# - "remove a subarray" → the removed part is a subarray, so prefix sums
# - "shortest" → store the **most recent** index (overwrite)
# - "not the whole array" → return −1 if the best is the whole array
#
# ### Key idea (one line)
#
# Let `r = total % p`. Remove the **shortest subarray whose sum has remainder
# `r`**. What is left then has remainder 0.
#
# ### How to get to the idea
#
# 1. The leftover must be divisible by `p`, so the removed part must have the
#    same remainder as the total, which is `r`.
# 2. The removed sum does not need to be exactly `total − multiple of p`.
#    It can be r, r+p, r+2p… Only the remainder matters.
# 3. A subarray sum is `end_total − start_total`. Its remainder is `r` when
#    `(end − start) % p == r`.
# 4. Rearranged, the earlier remainder needed is `(current_remainder − r) % p`.
# 5. Look it up in a dictionary of `{remainder: most recent index}`.
#
# ### Brute force
#
# ```python
# def minSubarray(nums, p):
#     n = len(nums)
#     total = sum(nums)
#     if total % p == 0:
#         return 0
#     best = n
#     for i in range(n):
#         removed = 0
#         for j in range(i, n):
#             removed += nums[j]
#             if (total - removed) % p == 0:
#                 best = min(best, j - i + 1)
#     return -1 if best == n else best
# ```
#
# - Time O(n²), space O(1).
# - **Slow part:** trying every start and end. A fixed end only needs one earlier
#   prefix with a certain remainder, and a dictionary finds that in O(1).
#
# ### Optimized code
#
# ```python
# class Solution:
#     def minSubarray(self, nums: list[int], p: int) -> int:
#         r = sum(nums) % p
#         if r == 0:
#             return 0
#         remainder_last_index = {0: -1}
#         current_prefix_sum = 0
#         min_length = len(nums)
#         for i in range(len(nums)):
#             current_prefix_sum += nums[i]
#             remainder = current_prefix_sum % p
#             needed = (remainder - r) % p
#             if needed in remainder_last_index:
#                 min_length = min(min_length, i - remainder_last_index[needed])
#             remainder_last_index[remainder] = i
#         return -1 if min_length == len(nums) else min_length
# ```
#
# ### What the dictionary means
#
# - Key: a remainder of the running total.
# - Value: the **latest** index where that remainder was seen.
# - `{0: -1}` is the empty prefix: "running total 0, just before index 0".
#   It lets a subarray starting at index 0 find its partner.
# - Order each step: **look up first, then store.**
#
# ### Dry runs
#
# **`[3, 1, 4, 2]`, p = 6:** total 10, `r = 4`
#
# | i | num | running total | remainder | needed | found?     | length | min |
# | - | --- | ------------- | --------- | ------ | ---------- | ------ | --- |
# | 0 | 3   | 3             | 3         | 5      | no         |        | 4   |
# | 1 | 1   | 4             | 4         | 0      | yes, at −1 | 2      | 2   |
# | 2 | 4   | 8             | 2         | 4      | yes, at 1  | 1      | 1   |
# | 3 | 2   | 10            | 4         | 0      | yes, at −1 | 4      | 1   |
#
# Answer: 1 (remove `[4]`).
#
# **`[5, 2, 2]`, p = 4:** total 9, `r = 1`
#
# - i = 0: total 5, remainder 1, needed 0. Found at −1, length 1.
#   Answer 1 (remove `[5]`).
# - This shows why `{0: -1}` is needed.
#
# ### Compared with earlier problems
#
# | Problem  | Goal                         | Dictionary key | Value stored   | Overwrite? |
# | -------- | ---------------------------- | -------------- | -------------- | ---------- |
# | 560      | count sum = k                | prefix sum     | count          | add 1      |
# | 525      | longest equal 0/1            | prefix sum     | first index    | never      |
# | 523      | good subarray, length ≥ 2    | remainder      | first index    | never      |
# | 974      | count divisible by k         | remainder      | count          | add 1      |
# | **1590** | **shortest with remainder r**| **remainder**  | **last index** | **always** |
#
# Rule: **longest → keep the first index. Shortest → keep the latest index.**
#
# ### Complexity
#
# - Time O(n): one pass for the total, one pass for the loop.
# - Space O(min(n, p)): at most one entry per distinct remainder.
#
# ### Mistakes I made
#
# 1. Thought the removed sum must be exactly `total − closest multiple`.
#    Wrong: only the **remainder** has to match.
# 2. Put the divisibility check inside the loop. It is a single check on the
#    whole array, before the loop.
# 3. Said to return −1 when already divisible. Correct: return **0**.
# 4. Wrote `needed = remainder - r` without `% p`. It can go negative.
# 5. Stored `remainder_last_index[needed] = i`.
#    Should store the **current remainder**.
# 6. Returned −1 always. Should return −1 only if `min_length == len(nums)`.
#
# ### Edge cases
#
# - Total already divisible → 0.
# - Only the whole array works (e.g. `[1, 2, 3]`, p = 7) → −1.
# - Single element, e.g. `[5]` with p = 3 → the only subarray is the whole
#   array → −1.
# - Removing a prefix (starts at index 0) → needs `{0: -1}`.
# - Large sums: Python is fine. In other languages use 64-bit integers.
#
# ### Interview line
#
# "Removing a subarray means the remaining sum is divisible by p, so the removed
# subarray must have the same remainder as the total. I use prefix remainders
# and a dictionary of the latest index per remainder, and look up
# `(current − r) % p` at each step. O(n) time, O(p) space.
# Brute force is O(n²)."
#
# ### Quick check
#
# 1. Why `{0: -1}` and not `{0: 0}`?
# 2. Why overwrite the index here, when 523 never overwrites?
# 3. Why `% p` on `needed`?
# 4. What does `min_length == len(nums)` mean?
#
# Answers:
# (1) −1 is the position before index 0, so lengths come out as `i + 1`.
# (2) Shortest wants the closest earlier match, which is the latest index.
# (3) A negative number would never match a stored remainder.
# (4) No valid shorter subarray was found, only the whole array, which is
#     not allowed.
