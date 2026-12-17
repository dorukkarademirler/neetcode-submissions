import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # 
        # check  every number of panana piles[i], add these up, 
        # number of hours you have to eat the bananas is h
        # bananas per hour is k
        # so 
        # in h hours I can eat all piles[i] 
        left, right = 1, max(piles)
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
            

            
        

        