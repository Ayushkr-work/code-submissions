class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = {}
        left = 0
        maximum = 0

        for right in range(len(s)):
            if s[right] in d:
                d[s[right]] += 1
            else:
                d[s[right]] = 1

            replacement = (right - left + 1) - max(d.values())

            while replacement > k:
                d[s[left]] -= 1
                left += 1
                replacement = (right - left + 1) - max(d.values())

            maximum = max(maximum, right - left + 1)

        return maximum