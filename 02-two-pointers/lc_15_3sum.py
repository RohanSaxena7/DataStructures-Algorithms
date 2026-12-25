"""
Problem: LC 15 - 3Sum
Section: Two Pointers
Pattern: Sort + Fixed Anchor + Sorted Squeeze (extends LC 167)
Tags: Two Pointers, Sorting, Duplicate Skipping
Trick: Sort to group duplicates and unlock inward squeeze; skip duplicate anchor i (with i>0) and duplicate l after each match.
Complexity: Time O(n^2) | Space O(1) extra (O(n) Timsort overhead, excluding output)
"""
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #result array to store
        res = []
        #sort the nums array
        nums.sort()
        #run a loop for i
        for i in range(0, len(nums)-2):
            #check for positives, break the loop
            if nums[i]>0:
                break
            #check for duplicate, skip over
            if i>0 and nums[i] == nums[i-1]:
                continue
            #set 2 pointers
            l = i+1
            r = len(nums)-1
            #run the 2 pointer loop for particular i
            while l<r:
                s = nums[i] + nums[l] + nums[r]
                if s<0:
                    l+=1
                elif s>0:
                    r-=1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    #move forward
                    l+=1
                    r-=1
                    #skip duplicate
                    while l<r:
                        if nums[l] == nums[l-1]:
                            l+=1
                        else:
                            break
        return res
