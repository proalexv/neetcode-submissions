class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # 1. Convert nums into set
        nums_as_set = set(nums)
        global_max = 0 

        # if nums have no prev num, it is the start of a seq and therfore must be tracked 
        for nums in nums_as_set: 
            # this is not the start of a seq, skip
            current_max = 0
            if nums - 1 in nums_as_set:
                continue
            else: 
                current_max += 1
                while nums + 1 in nums_as_set:
                    current_max += 1
                    nums = nums + 1
                global_max = max(global_max, current_max)
        
        return global_max


                    
        