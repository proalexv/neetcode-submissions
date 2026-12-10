class Solution:
    def countBits(self, n: int) -> List[int]:
        answer = []
        for num in range(n + 1): 
            number_of_ones_per_num = 0
            binary_representation =  format(num, "b")   
            for char in binary_representation: 
                if char == "1":
                    number_of_ones_per_num  += 1
            answer.append(number_of_ones_per_num)
            
        return answer


