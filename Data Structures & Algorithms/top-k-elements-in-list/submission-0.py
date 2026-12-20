class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}

        for i in nums:
            if i in d:
                d[i]=d[i]+1
            else:
                d[i]=1
        
        result= sorted(d,key=lambda i: d[i],reverse = True)
        return result[:k]
