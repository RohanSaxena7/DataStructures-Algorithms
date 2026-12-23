"""
Problem: LC 238 - Product of Array Except Self
Pattern: Prefix & Suffix Products (2-Pass In-Place)
Trick: Pass 1 stores running left product (prefix) in res; Pass 2 multiplies running right product (postfix) in-place.
Complexity: Time O(n) | Space O(1) extra space (excluding output array)
"""
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        #creating result array
        res = [1] * len(nums)

        #creating prefix
        prefix = 1
        for i in range(len(nums)):
            #storing it in result array
            res[i] = prefix
            prefix *= nums[i]
        #creating postfix and multiplying in result
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res
