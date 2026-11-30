class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l, r = 0, len(nums)-1

        seen = {}

        for i in range(len(nums)):
            comp = target - nums[i]
            if comp in seen and i != seen[comp]:
                return [seen[comp], i]
            seen[nums[i]] = i
        
        return [0,0]