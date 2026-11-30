from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        code1 = defaultdict(list)

        for word in strs:
            code = [0] * 26
            for char in word:
                code[ord(char) - 97] += 1
            
            tmp = "".join(str(code))
            code1[tmp].append(word)
        
        return list(code1.values())