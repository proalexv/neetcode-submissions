class Solution:
    def findMin(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1
        midpoint = 0
        while L < R: 
            midpoint = (L + R) // 2 
            if  nums[midpoint] > nums[R]: 
                L = midpoint + 1
            elif nums[midpoint] < nums[R]:
                R = midpoint 
        return nums[L]
        