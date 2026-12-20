class Solution:
    def isPalindrome(self, s: str) -> bool:
        result =[]
        for i in s:
            if i.isalnum():
                result.append(i.lower())
        left = 0
        right = len(result)-1

        while left  < right:
            if result[left] != result[right]:
                return False
            left+=1
            right-=1
        return True