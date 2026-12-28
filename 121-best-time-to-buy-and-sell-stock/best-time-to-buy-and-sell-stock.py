class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        profit = 0

        for price in prices[1:]:
            if price < min_price:
                min_price = price
            else:
                cp = price - min_price
                if cp > profit:
                    profit = cp

        return profit