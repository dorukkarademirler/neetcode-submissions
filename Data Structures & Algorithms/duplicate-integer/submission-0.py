class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d = set()
        for elem in nums:
            if elem not in d:
                d.add(elem)
            else:
                return True
        return False
        