class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        max_profit = 0

        for i in range(1,len(prices)):
            print(i, left, prices[left], prices[i])
            if prices[left] > prices[i]:
                left = i
            else:
                profit = prices[i] - prices[left]
                max_profit = max(max_profit, profit)
        return max_profit

        