class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # seen = set()
        # for num in nums:
        #     if num in seen:
        #         seen.remove(num)
        #     else:
        #         seen.add(num)
        
        # return seen.pop()
        # Any number n XOR with 0 returns n
        result = 0
        # XOR all numbers together, the numbers appering twice will cancel eachother out and result will only increment by the lone numer
        for num in nums: 
            result = result ^ num 
        return result
        