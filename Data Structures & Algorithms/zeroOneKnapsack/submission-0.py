class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        n = len(profit)
        dp = [0] * (capacity + 1)

        for i in range(n):
            # Traverse backwards so each item is only used once
            for c in range(capacity, weight[i] - 1, -1):
                dp[c] = max(dp[c], profit[i] + dp[c - weight[i]])
        
        return dp[capacity]