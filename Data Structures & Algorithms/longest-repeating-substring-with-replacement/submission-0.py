from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # !TODO: Consider edge cases like 0 or 1 length. 
        
        L = 0 
        global_max_length = 0
        char_freq = defaultdict(int)
        
        for R in range(len(s)):
            # ADD
            char_freq[s[R]] += 1
            
            while ((R - L + 1) - (max(char_freq.values()))) > k: 
                # SRHINK
                char_freq[s[L]] -= 1
                L += 1

            
            # RECORD
            most_frequent_char_count = max(char_freq.values())
            global_max_length = max(global_max_length, (R - L + 1))
        
        return global_max_length