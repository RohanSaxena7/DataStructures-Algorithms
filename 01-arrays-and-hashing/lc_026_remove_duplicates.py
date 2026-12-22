"""
Problem: LC 26 - Remove Duplicates from Sorted Array
Pattern: In-Place Read/Write Pointers
Trick: Sorted array means duplicates are adjacent; overwrite front with insert_pos.
Complexity: Time O(n) | Space O(1)
"""
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)
        return False
