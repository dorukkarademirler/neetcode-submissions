class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [1] * len(nums)

        multipliers_left = 1
        multipliers_right = 1

        for i in range(0, len(nums)):
            result[i] = multipliers_left
            multipliers_left *= nums[i]

        for i in range(len(nums)-1, -1, -1):
            result[i] *= multipliers_right
            multipliers_right *= nums[i]
        return result
