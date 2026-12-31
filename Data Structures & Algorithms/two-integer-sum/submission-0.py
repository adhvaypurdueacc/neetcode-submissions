class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            needednum = target - num
            if needednum in seen:
                return[seen[needednum], i]
            else:
                seen[num] = i
                
            