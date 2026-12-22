class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxsub = 0
        left = 0
        right = 0
        curr = 0
        check = set()
        if not s: 
            return 0
        if len(s) == 1:
            return 1
            
        while right < len(s):
            if s[right] in check:
                curr = right - left

                maxsub = max(maxsub, curr)
                check.remove(s[left])
                left += 1
                continue
            
            maxsub = max(maxsub,right + 1 - left)
            
            check.add(s[right])

            right += 1
        return maxsub
        