#https://leetcode.com/problems/xor-queries-of-a-subarray/description/

#Brute force approach
class Solution:
    def xorQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        result=[]
        for query in queries:
            left,right=query[0],query[1]
            XOR_VAL=0
            for i in range(left,right+1):
                XOR_VAL=XOR_VAL^arr[i]
            result.append(XOR_VAL)
        return result
                
# Time complexity = O(n*m) where n is the number of queries and m is the average length of arr in the range
# Space complexity = O(1)

#Optimal approach
class Solution:
    def xorQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        prefix=[0]*(len(arr)+1)
        for i in range(len(arr)):
            prefix[i+1] = prefix[i]^arr[i]
        result=[]
        for query in queries:
            left,right=query[0],query[1]
            result.append(prefix[right+1]^prefix[left])
        return result

# Time complexity = O(n+m) where n is the number of elements in arr and m is the number of queries
# Space complexity = O(n) where n is the number of elements in arr
