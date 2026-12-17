class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = " ".join(c for c in s if c.isalnum())
        s_rev = " ".join(c for c in s if c.isalnum())[::-1]
        return s.lower() == s_rev.lower()
        