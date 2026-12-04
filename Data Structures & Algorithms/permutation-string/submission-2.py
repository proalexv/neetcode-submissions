from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        n = len(s1)
        n2 = len(s2)
        if n > n2: 
            return False
        L = 0
        R = n - 1

        s1_dict = defaultdict(int)
        s2_dict = defaultdict(int)

        for char in s1:
            s1_dict[char] += 1

        for i in range(n):
            s2_dict[s2[i]] += 1

        if s1_dict == s2_dict:
            return True

        while R < len(s2) - 1:               # 2. was <= len(s2), went out of bounds
            s2_dict[s2[L]] -= 1
            if s2_dict[s2[L]] == 0:          # 3. remove zero counts so == works
                del s2_dict[s2[L]]
            L += 1
            R += 1
            s2_dict[s2[R]] += 1

            if s1_dict == s2_dict:
                return True

        return False