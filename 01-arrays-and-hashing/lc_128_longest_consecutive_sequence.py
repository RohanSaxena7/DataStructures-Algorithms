"""
Problem: LC 128 - Longest Consecutive Sequence
Pattern: Hash Set (Sequence Starter / Number Line Islands)
Trick: Convert to set for O(1) lookups; only count forward when (num - 1) is missing so each sequence is measured once.
Complexity: Time O(n) | Space O(n)
"""
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #convert list into set
        numSet = set(nums)
        #set a final_length that we can return
        final_length = 0
        #check starting from the start of the sequence
        for num in nums:
            if (num-1) not in numSet:
                length = 1
                while (num+length) in numSet:
                    length+=1
                final_length = max(final_length, length)
        return final_length
