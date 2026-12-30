#https://leetcode.com/problems/find-the-substring-with-maximum-cost/

class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: list[int]) -> int:
        letter_score = [i+1 for i in range(26)]

        for i in range(len(chars)):
            letter_score[ord(chars[i])-ord('a')] = vals[i]
        
        numbers=[]

        for character in s:
            numbers.append(letter_score[ord(character)-ord('a')])
        
        best_ending_here=0
        best=0
        for num in numbers:
            best_ending_here=max(num,best_ending_here+num)
            best=max(best,best_ending_here)
        return best

