class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        """
        2 4 5 3 1 2
        l   r
        5 4 5 3 1 2
          l r
        5 5 5 3 1 2
            l r
        5 5 3 3 1 2
              l r
        5 5 3 2 1 2
                l r
        5 5 3 2 2 1
                          
        """

        left, right = 0, 1
        while left < len(arr):
            maxNum = 0
            while right < len(arr):
                maxNum = max(maxNum, arr[right])
                right +=1
            
            arr[left] = maxNum
            left += 1
            right = left + 1
        
        arr[-1] = -1
        
        return arr
            
        