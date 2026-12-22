class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        result = []
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1

        key=sorted(d,key=d.get,reverse=True )

        for i in range(k):
            result.append(key[i])
        return result