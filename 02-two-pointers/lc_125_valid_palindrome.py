"""
Problem: LC 125 - Valid Palindrome
Pattern: Two Pointers (Opposite Ends)
Trick: Converge l and r inward, skipping non-alphanumeric chars with .isalnum() and comparing .lower() in-place.
Complexity: Time O(n) | Space O(1)
"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        #2 pointers left and right
        l = 0
        r = len(s)-1
        while l<r:
            #to skip over spaces and other non letters
            while l<r and not s[l].isalnum():
                l+=1
            while l<r and not s[r].isalnum():
                r-=1
            #see if characters match or not
            if s[l].lower() != s[r].lower():
                return False
            #update l and r
            l+=1; r-=1
        return True
