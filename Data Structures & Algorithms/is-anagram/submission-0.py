class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        c = {}
        if len(s) != len(t):
            return False
        for ch in s:
            c[ch] = c.get(ch, 0) + 1
        for ch in t:
            c[ch] = c.get(ch, 0) - 1
            if c[ch] < 0:
                return False
        return True
 
        