class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L, R = 0, 1 
        global_profit = 0 

        while R < len(prices):
            # if profitable, calcualte profit
            if prices[R] > prices[L]:
                profit = prices[R] - prices[L]
                global_profit = max(global_profit, profit)
            if prices[R] < prices[L]:
                L = R
            
            R += 1



        return global_profit


# time: o(n)
# space: o(1)