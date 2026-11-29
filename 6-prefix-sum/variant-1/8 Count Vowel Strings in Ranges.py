#https://leetcode.com/problems/count-vowel-strings-in-ranges/description/

#Brute force approach
class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels="aeiou"
        result=[]
        for query in queries:
            left,right=query[0],query[1]
            count=0
            for i in range(left,right+1):
                if words[i][0] in vowels and words[i][-1] in vowels:
                    count+=1
            result.append(count)
        return result

# Time complexity = O(n*m) where n is the number of queries and m is the average length of words in the range
# Space complexity = O(1)
        

#Optimal Approach
class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels="aeiou"

        valid_words=[]
        for word in words:
            if word[0] in vowels and word[-1] in vowels:
                valid_words.append(1)
            else:
                valid_words.append(0)
        
        prefix=[0]*(len(words)+1)
        for i in range(len(words)):
            prefix[i+1]=prefix[i]+valid_words[i]
        
        result=[]
        for query in queries:
            left,right=query[0],query[1]
            result.append(prefix[right+1]-prefix[left])
        return result
# Time complexity = O(n+m) where n is the number of words and m is the number of queries
# Space complexity = O(n) where n is the number of words