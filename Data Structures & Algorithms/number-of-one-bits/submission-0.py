class Solution:
    def hammingWeight(self, n: int) -> int:
        bin_representation = format(n, 'b')

        answer = 0
        for char in bin_representation: 
            if char == "1":
                answer += 1
        
        return answer 
