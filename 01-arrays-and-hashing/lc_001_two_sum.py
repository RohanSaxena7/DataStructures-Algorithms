"""
Problem: LC 1 - Two Sum
Pattern: Hash Map (Complement Lookup)
Trick: Store value -> index as you scan; check if (target - num) is already in seen before inserting.
Complexity: Time O(n) | Space O(n)
"""
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #dictionary to store the numbers we went over
        seen = {}
        #run a loop over indices
        for i in range(len(nums)):
            #looking at the number we want to reach target
            needed = target - nums[i]
            #if the number we want is in the dictionary, return both indices
            if needed in seen:
                return [seen[needed], i]
            #else we add that number to the dictionary
            else:
                #key is the number and index is it's index in nums array
                seen[nums[i]] = i
