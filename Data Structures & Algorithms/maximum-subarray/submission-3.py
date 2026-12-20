class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsum = nums[0]
        currsum = 0
        for elem in nums:
            currsum += elem
            maxsum= max(currsum, maxsum)
            if currsum < 0:
                currsum = 0
        return maxsum