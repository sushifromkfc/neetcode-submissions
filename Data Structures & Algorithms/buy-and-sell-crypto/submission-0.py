class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]#cheapest price yet
        max_profit = 0#highest price yet

        for price in prices:
            if price < min_price:
                min_price = price
            
            profit = price - min_price
            if profit > max_profit:
                max_profit = profit
                
        return max_profit
        
        