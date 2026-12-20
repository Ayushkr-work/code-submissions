class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        count=0
        longest = 0
        for i in nums:
            if i-1 not in s:
                current = i
                count=1
                while current + 1 in s:
                    current+=1
                    count+=1
                longest = max(count,longest)
        return longest 