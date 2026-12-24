"""
Problem: LC 167 - Two Sum II - Input Array Is Sorted
Pattern: Two Pointers (Sorted Squeeze)
Trick: Start l at 0 and r at end; shift l right if sum is too small, r left if too big, and return 1-based [l+1, r+1].
Complexity: Time O(n) | Space O(1)
"""
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #create 2 pointers
        l = 0
        r = len(numbers) - 1
        #traverse
        while l<r:
            #case where current sum = target
            current = numbers[l] + numbers[r]
            if current == target:
                #return 1-indexed values
                return [l+1,r+1]
            #when current sum< target, we move left pointer up
            elif current < target:
                l+=1
            #when current sum> target, move right pointer down by 1
            else:
                r-=1
        #return at end to keep return type aligned
        return []
