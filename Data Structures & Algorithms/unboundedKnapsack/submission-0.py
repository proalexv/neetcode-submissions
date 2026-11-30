class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # dp[c] will store the max profit we can get with capacity c
        dp = [0] * (capacity + 1)
        print(len(dp))

        # Iterate through every possible capacity from 0 to max capacity
        for c in range(capacity + 1):
            # Try every item and see if it can improve the profit at capacity c
            for i in range(len(profit)):
                if weight[i] <= c: #
                    # If the item fits, check if taking it improves the result
                    dp[c] = max(dp[c], profit[i] + dp[c - weight[i]])

        return dp[capacity]
