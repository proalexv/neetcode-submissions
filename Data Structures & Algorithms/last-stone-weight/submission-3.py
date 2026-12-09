class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        # MAX_HEAPIFY(STONE) allowing easier reterival of max stones 
        heapq.heapify_max(stones)
        
        # pop from the top 2 elements, smash the result together, and if there remain weight, insert on the top of the heap
        while(len(stones) > 1):
            first_biggest_stone = heapq.heappop_max(stones)
            secound_biggest_stone = heapq.heappop_max(stones)

            new_stone = first_biggest_stone - secound_biggest_stone
            
            if(new_stone != 0): 
                heapq.heappush_max(stones, new_stone)
        
        if (stones):
            return heapq.heappop_max(stones)
        else: 
            return 0 
        # keep going untill 1 stone remains. 