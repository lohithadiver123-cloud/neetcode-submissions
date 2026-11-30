class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l=0
        h=len(numbers)-1
        
        while l < h:
            sum=0
            sum=numbers[l]+numbers[h]
            if sum > target:
                h-=1
            elif sum < target:
                l=l+1
            elif sum== target:
                return [l+1,h+1]        
        
