class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Optimzed linear solution with two pointers
        # heights = [1,7,2,5,4,7,3,6]
        #   indexs   0 1 2 3 4 5 6 7 
        L, R = 0, len(heights) - 1
        global_max_area = 0 
        
        while L < R: 
            area = min(heights[L], heights[R]) * abs(L - R)
            global_max_area = max(global_max_area, area)
            if heights[L] <=heights[R]:
                L += 1
            else: 
                R -= 1
        return global_max_area
            




    # Brute Force  
    # Time is O(n^2), space is O(1)
    # heights = [1,7,2,5,4,7,3,6]
    #   indexs   0 1 2 3 4 5 6 7  
        # global_max_area = 0 
            
        # for i in range(len(heights)):
        #     for j in range(len(heights)):
        #         if i != j: 
        #             # h x w 
        #             area = min(heights[i], heights[j]) * abs(i - j)
        #             global_max_area = max(global_max_area, area)
        # return global_max_area