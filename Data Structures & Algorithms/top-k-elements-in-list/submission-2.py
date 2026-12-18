from collections import Counter 
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Example: nums = [1,2,2,3,3,3]
        freq = defaultdict(int)
        bucketsort = [[] for i in range(len(nums) + 1)]
        answer = []
        # 1. Counting the freq of element [3: 3, 2: 2, 1: 1 ]
        for num in nums: 
            freq[num] += 1
    

        # 2. Bucket sort, the index represents the freq of nums, the value is the actual number 
        # based on len(nums)
        # index = [1,2,3,4,5,6]
        # values = [1  2  3   ]

        for index,frq in freq.items():
            bucketsort[frq].append(index)
        
        # 3. Loop bucket sort backwards, reteriving k element and appending to an answer arrary, returning the result.
        #  <---------------------
        # index = [1,2,3,4,5,6]
        # values = [1  2  3   ]
        # return [3, 2]

        for i in range( len(bucketsort) - 1, 0, -1 ): 
            if bucketsort[i]: 
                for num in bucketsort[i]: 
                    answer.append(num)
                    if len(answer) == k: 
                        return answer



        



        
        
        
        
        
        
        
        
        
        # answer = []
        # counts = Counter(nums)
        # for index, count in counts.most_common(k):
        #     answer.append(index)
        # return answer
        
        
        
        # Brute Force TOO SLOW 
        # 1. We can loop through the arary counting the occurences of each elements 
        # freq = Counter(nums)
        # answer= []
        # for pair in freq.most_common(k):
        #     answer.append(pair[0])
        # return answer
        # 2. We can then grab the kth largest elements and return said elements in an arrary
        # Clever trick
        # freq = Counter(nums) 
        # answer = []
        
        # freq_index = [0] * ((len(nums) + 1))
        # for key, value in freq.items(): 
        #     freq_index[value].append(key)

        # for i in [range(len(nums)),0,-1]:
        #     while k: 
        #         for element in nums[i]:
        #             answer.append(answer)
        #     k -= 1
        #     i -= 1
