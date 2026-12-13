class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # !todo: edge case of <2
        memo = {0: 0, 1: 0}
        last_stair_case= len(cost) # n + 1
         
        
        def min_cost(index): 
            if index in memo: 
                return memo[index]
            else:
                memo[index] = min (min_cost(index - 1) + cost[index - 1], min_cost(index - 2) + cost[index - 2])
                return memo[index]
        
        return min_cost(last_stair_case) 