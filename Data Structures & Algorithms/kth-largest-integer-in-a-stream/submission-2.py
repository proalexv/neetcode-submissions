class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = nums
        self.k = k 
        
        self.nums_heap = nums.copy()
        heapq.heapify(self.nums_heap)
        
        while len(self.nums_heap) > k: 
            # pop smallest element.  [,5,6,7]
            heapq.heappop(self.nums_heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.nums_heap, val)
        if len(self.nums_heap) > self.k:
            heapq.heappop(self.nums_heap)
        return self.nums_heap[0]
        
