class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = []
        result = []
        def dfs(i):
            if len(permutations) == len(nums):
                result.append(permutations[:])
                return
            for num in nums:
                if num not in permutations:
                    permutations.append(num)
                    dfs(i+1)
                    permutations.pop()

        dfs(0)

        return result
        