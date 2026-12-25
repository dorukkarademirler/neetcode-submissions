class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subset = []
        result = []

        def dsf(i):
            if i == len(nums):
                result.append(subset[:])
                return
                
            subset.append(nums[i])
            dsf(i+1)
            subset.pop()
            dsf(i+1)

        dsf(0)
        return result
