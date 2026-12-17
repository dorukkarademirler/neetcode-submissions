class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_so_far = 1000000
        pointer = 0
        max_profit = 0
        for elem in prices:
            curr_profit = elem - min_so_far
            if elem < min_so_far:
                min_so_far = elem
            max_profit = max(max_profit, curr_profit)
            print(max_profit)

        return max_profit