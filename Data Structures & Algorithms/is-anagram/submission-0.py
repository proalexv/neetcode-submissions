class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        # Store binary code
        storeS = [0] * 26
        storeT = [0] * 26

        for i in range(len(s)):
            storeS[ord(s[i]) - 97] += 1
            storeT[ord(t[i]) - 97] += 1

        return storeS == storeT
