class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # 1 2 3 4 1(5) 2 3 4 5 1, 2, 3 
        
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                index = i - coin
                if index >= 0:
                    dp[i] = min(dp[index] + 1, dp[i])

        if dp[amount] == float('inf'):
            return -1
        return dp[amount]
