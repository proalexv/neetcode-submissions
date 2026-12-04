class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        string_set = set()
        largest_string_length = 0

        for R in range(len(s)):
            while s[R] in string_set:
                string_set.remove(s[L])
                L += 1

            string_set.add(s[R])
            W = R - L + 1
            largest_string_length = max(W, largest_string_length)

        return largest_string_length
        
        
        
        
        
        # if len(s) == 0 or len(s) == 1: 
        #     return len(s)

        # # loop through the array, adding uniqeue elements and saving the length to a global_max value 
        
        # max_substring_length = 0 
        # max_substring = set()
        # for char in s: 
        #     if char in max_substring: 
        #         max_substring_length = max(max_substring_length, len(max_substring))
        #         max_substring = set()
        #         max_substring.add(char)
        #     else: 
        #         max_substring.add(char)
        # max_substring_length = max(max_substring_length, len(max_substring))
        
        # return max_substring_length

        # create a sliding window up to the size of a repeated charcters 


        # when a repeat happens, we move our sliding window to start at the repeated chactesr 
        # and repeat our calculation untill we reach the end of the array 

        # Time: O(n)
        # Space: O(K), where k is the number of the length of the longest substring 