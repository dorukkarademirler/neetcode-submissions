class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        sett = set()
        i = 0
        j = 1
        x = len(nums) - 1
        k = x
        nums.sort()
        print(nums)
        while i < len(nums) - 2:

            if (nums[i] + nums[j] + nums[k] == 0):
                if ((nums[i], nums[j], nums[k])) not in sett:
                    sett.add((nums[i], nums[j], nums[k]))
                    result.append([nums[i], nums[j], nums[k]])
                j += 1
                k -= 1

            elif (nums[i] + nums[j] + nums[k] > 0): 
                k -= 1
            elif (nums[i] + nums[j] + nums[k] < 0):
                j += 1
            if j >= k:
                i += 1
                j = i + 1
                k = x

        return result

        