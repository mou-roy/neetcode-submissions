class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        l = 0
        res = 0

        for r in range(len(s)):
            # If duplicate found, shrink window from the left
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1

            # Add current character to the window
            charSet.add(s[r])

            # Window length = right - left + 1
            res = max(res, r - l + 1)

        return res