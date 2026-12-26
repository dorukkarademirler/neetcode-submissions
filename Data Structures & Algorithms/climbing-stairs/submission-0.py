class Solution:
    def climbStairs(self, n: int) -> int:
        # 1, 2, 3, 5, 8
        if n == 1:
            return 1
        elif n == 2:
            return 2
        lst = [0] * n
        lst[0] = 1
        lst[1] = 2
        for i in range(2, n):
            lst[i] = lst[i-1] + lst[i-2]
        
        return lst[i]

        
        