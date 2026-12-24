class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        permutations = []

        def dsf(i, total):
            if i == len(nums):
                result.append(permutations[:])
                return
            for num in nums:
                if num not in permutations:
                    permutations.append(num)
                    dsf(i+1, sum(permutations))
                    permutations.pop()

        dsf(0,0)
        return result