class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        answer = []
        
        for i in range(n):
            
            # catch dups
            if i > 0 and nums[i] == nums[i - 1]: 
                continue
            # pointers, calculate solutions
            lo, hi = i + 1, n - 1
            
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi] 
                if total == 0: 
                    answer.append([nums[i], nums[lo], nums[hi]])
                    lo, hi = lo + 1, hi - 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    while lo < hi and nums[hi] == nums[ + 1]:
                        hi -= 1
                
                elif total > 0: 
                    hi = hi - 1
                elif total < 0: 
                    lo = lo + 1 
        return answer
                
            
                



