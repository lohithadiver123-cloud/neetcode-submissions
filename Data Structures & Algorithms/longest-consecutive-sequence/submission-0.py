class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n=len(nums)
        uni=set(nums)
        count=0
        high=0
        for num in uni:
            if num-1 not in uni :
                i=num+1
                count+=1
                while i in uni:
                    count=count+1
                    i=i+1
                high=max(count,high)
                count=0
        return high



        