class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hm=set()
        i=0
        j=1
        high=0
        for j in range(len(s)):
            while s[j] in hm:
                hm.remove(s[i])
                i=i+1
            hm.add(s[j])
            high=max(high,j-i+1)
        return high       
        
        


        

        
        