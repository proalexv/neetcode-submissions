class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        answer = []
        heapq.heapify_max(answer)
        [1,2,3,4,5,6]
        for x, y in points:
            distance =  x**2 + y**2 
            heapq.heappush_max(answer,(distance, x, y))
            while len(answer) > k: 
                heapq.heappop_max(answer)
 
        
        #Convert this heap into an arrary 
        answer_array = []
        while answer: 
            distance,x, y = heapq.heappop_max(answer)
            answer_array.append([x,y])
        
        return answer_array