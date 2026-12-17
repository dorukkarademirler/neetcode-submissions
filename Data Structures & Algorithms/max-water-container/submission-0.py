class Solution:
    def maxArea(self, heights: List[int]) -> int:
        currArea = 0
        maxArea = 0
        left = 0
        right = len(heights) - 1
        while left < right:
            width = right - left
            maxheight = min(heights[left], heights[right])
            CurrentArea = width * maxheight
            maxArea = max(maxArea, CurrentArea)
            if heights[left] < heights[right]:
                left += 1 
            else:
                right -= 1
        return maxArea
            

        # (1,1), (2,7), (3,2), (4,5), (5,4), (6,7), (7,3), (8,6)


        







            
        