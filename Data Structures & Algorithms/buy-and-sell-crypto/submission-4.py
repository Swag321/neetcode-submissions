class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit = 0
        maxP = 0

        if not prices or len(prices) == 1:
            return maxP

        buy = prices[0]

        for price in prices:
            if price > buy:
                profit = price - buy
                maxP = max(maxP, profit)
            else:
                buy = price
        
        return maxP