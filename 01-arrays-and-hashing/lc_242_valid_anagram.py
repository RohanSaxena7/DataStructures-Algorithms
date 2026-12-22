"""
Problem: LC 242 - Valid Anagram
Pattern: Hash Map (Frequency Counter)
Trick: Check length first; count frequencies in s (+1), then cancel out with t (-1), returning False if missing or already 0.
Complexity: Time O(n) | Space O(1) for fixed alphabet / O(n) for Unicode
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        #create dictionary
        count = {}
        #fillup the keyvalue pairs in dict
        for char in s:
            if char in count:
                #increase value of char key by 1
                count[char] += 1
            else:
                #add the key to the dict
                count[char] = 1
        #run the loop through 't' to check
        for char in t:
            if char not in count or count[char] == 0:
                return False
            else:
                count[char] -= 1
        #return true if everything passes
        return True
