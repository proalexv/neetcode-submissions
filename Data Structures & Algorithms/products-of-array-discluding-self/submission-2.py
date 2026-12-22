class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Brute Force
        # 1. At each index, multiple all elements other then the index and find the result, store in a new index 
        # Time would be O(n^2) and space would be O(n)

        # 2.Better would be to multiply all elements together to find the lump sum, then loop throught the array and at each index divde
        # Time would be O(n) and space would be O(n)

        # total_arrary_product = 1 
        # for num in nums: 
        #     total_arrary_product *= num 
        
        # res = []

        # for num in nums: 
        #     if num != 0: 
        #         res.append( total_arrary_product // num)
        #     else: 
        #         res.append()
        #     # res.append(total_arrary_product)
        # return res 


        # Prefix and Postfix approach 
        # Example: nums=[1,2,4,6]
        n = range(len(nums)) #(4)
        prefix = []
        postfix = [0] * len(nums)
        running_product = 1
        
        for i in (n):
            running_product *= nums[i]
            prefix.append(running_product)
         # Example: prefix=[1,2,8,48]
        
        running_product = 1
        
        for i in range((len(nums) - 1), -1, -1):
           running_product *= nums[i]
           postfix[i] = running_product
            # running_product *= nums[i]
            # postfix.append(running_product)
        # Example: postfix=[6,24,48,48]

        # postfix.reverse()    
        # Example: postfix=[48,48,24,6]

        res = []
        
        for i in range(len(nums)):
            if i == 0:
                res.append(postfix[i + 1]) 
            elif i == (len(nums) - 1 ): 
                res.append(prefix[i - 1])
            else: 
                res.append(prefix[i-1] * postfix[i + 1])
        return res




