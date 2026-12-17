import math
class Solution:

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        left = 1
        right = max(piles)

        while left < right:
            middle = (left + right) // 2
            total = 0
            for pile in piles:
                total += math.ceil(pile / middle)
            if total <= h:
                right = middle
            else:
                left = middle + 1
        return left

