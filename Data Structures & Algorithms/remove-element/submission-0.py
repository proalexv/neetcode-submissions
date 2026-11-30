class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        res = []
        """
        2, 3, 4, 1, 1
                 l  r
        """

        left = 0
        right = 0

        while left < len(nums) and right < len(nums):
            if nums[left] == val:
                if right <= left:
                    right = left + 1
                while right < len(nums) and nums[right] == val:
                    right += 1
                
                if right < len(nums):
                    nums[left], nums[right] = nums[right], nums[left]
                else:
                    break
            left += 1
        
        return left
