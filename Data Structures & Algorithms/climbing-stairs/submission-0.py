class Solution:
    def climbStairs(self, n: int) -> int:
        memo={}
        k=n
        def func(k):
            if k in memo:
               return memo[k]
            if k <=1:
                return 1
            else:
                memo[k]=func(k-1)+func(k-2)
            return memo[k]       
        return func(k)
     
        