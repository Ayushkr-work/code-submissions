class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}

        for index, i in enumerate(nums):
            comp = target - i
            if comp in d:
                return [d[comp],index]
            else:
                d[i]= index