class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, ch in enumerate(nums):
            need = target - ch
            if need in seen:
                return [seen[need], index]
            # Store the current element we are on, in case we need it later
            seen[ch] = index