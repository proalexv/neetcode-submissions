class Solution:
    def climbStairs(self, n: int) -> int:
         # todo edge cases:
        if n == 1 or n == 2: 
            return n
        dp = [0,1,2]
        i = 2
        while i < n:
            i += 1
            temp_value = dp[2]
            dp[2] = dp[2] + dp[1] 
            dp[1] = temp_value
        return dp[2]
    #    Top down memorization
        # memo = {1: 1, 2: 2}
        # def fib(n):
        #     if n in memo: 
        #         return memo[n]
        #     else: 
        #         memo[n] = fib(n-1) + fib(n-2)
        #         return memo[n]
        # return fib(n)
    #    Bottom up Tabulation
   

