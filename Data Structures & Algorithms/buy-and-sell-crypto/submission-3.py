class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        i=0
        j=1
        profit=0
        while i <j and j<n:
            cp=prices[j]-prices[i]
            if cp>profit:
                profit=cp
            elif cp <0:
                i=j
            j=j+1    
        return profit       

