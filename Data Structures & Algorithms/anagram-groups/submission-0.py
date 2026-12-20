class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}

        for i in strs:
            result=''.join(sorted(i))

            if result in d:
                d[result].append(i)
            else:
                d[result]=[i]
        return list(d.values())