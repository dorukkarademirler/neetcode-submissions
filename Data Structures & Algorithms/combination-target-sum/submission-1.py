class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        combinations = []
        def dfs(i, total):
            if total == target:
                result.append(combinations[:])
                return
            elif i == len(nums):
                return
            elif total > target:
                return
            combinations.append(nums[i])
            dfs(i, sum(combinations))
            combinations.pop()
            dfs(i+1, sum(combinations))
        dfs(0,0)
        return result
            
        