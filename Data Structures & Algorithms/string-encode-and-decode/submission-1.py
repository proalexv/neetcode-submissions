class Solution:

    def encode(self, strs: List[str]) -> str:
        # strs = ["Hello","World"]
        # encode it like this, num reprsents the length of the word and we have a delimantor # to indcate start of the word

        # strs = ["5#Hello5#World"]
        answer = ""
        for strings in strs: 
            length_of_string = str(len(strings))
            answer += length_of_string + "#" + strings

        return answer 
    def decode(self, s: str) -> List[str]:
        res, i = [], 0 

        while i < len(s): #(14)
            j = i #(0)
            while s[j] != "#":
                j += 1 #(1)
            length_of_string = int(s[i:j])
            string_to_append = s[j+1:j+ 1 + length_of_string]
            res.append(string_to_append)
            i = j + length_of_string + 1 #(7)
        
        return res

