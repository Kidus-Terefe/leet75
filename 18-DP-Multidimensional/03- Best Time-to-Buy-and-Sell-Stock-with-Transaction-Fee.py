class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        cash = 0
        hold = -prices[0]

        for price in prices:
            if hold + price - fee > cash:
                cash = hold + price - fee

            if cash - price > hold:
                hold = cash - price

        return cash
