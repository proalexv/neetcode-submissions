class Solution:
    def rob(self, nums: List[int]) -> int:
        last_index = len(nums) - 1
        if last_index == 0:
            return nums[0]
        elif last_index == 1:
            return max(nums[0], nums[1])
            
        memo = {0:nums[0], 1: max(nums[0], nums[1])}
        def max_value_at_step(index):
            # Base Cases 
            if index in memo: 
                return memo[index]
            else:  
                memo[index] =  max(max_value_at_step(index -1), max_value_at_step(index - 2) + nums[index] )
                return memo[index]
        
        return max_value_at_step(last_index)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # top-down memoization
        # n = len(nums)

        # if n == 1: 
        #     return nums[0]
        # if n == 2: 
        #     return max(nums[0], nums[1])

        # memo = {0:nums[0], 1:max(nums[0], nums[1]) }
        
        # def dfs(i):
        #     if i in memo:
        #         return memo[i]
        #     else: 
        #         memo[i] = max(nums[i] + dfs(i-2), dfs(i-1))
        #         return memo[i]
        
        # return dfs(n-1)
