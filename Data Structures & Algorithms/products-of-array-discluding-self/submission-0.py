class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        l = [1] * n
        r = [1] * n
        for i in range(1, len(nums)):
            l[i] = l[i - 1] * nums[i-1]
        for j in range(n - 2, -1, -1):
            r[j] = r[j + 1] * nums[j+1]
        for k in range(n):
            nums[k]=l[k]*r[k]
            
        return nums
