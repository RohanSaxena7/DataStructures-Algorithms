"""
Problem: LC 347 - Top K Frequent Elements
Pattern: Hash Map + Bucket Sort (Index-as-Frequency)
Trick: Count frequencies in a dict, place numbers into buckets[freq], then scan buckets right-to-left until k items are collected.
Complexity: Time O(n) | Space O(n)
"""
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        #create a dict to store the nums with frequencies
        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        
        #create a bucket to place these nums
        bucket = []
        for _ in range (len(nums) + 1):
            bucket.append([])
        #in the bucket we will place the numbers
        for num,freq in count.items():
            bucket[freq].append(num)
        #create a 'result' list to add the solutions to
        result = []
        #traverse the bucket right to left
        for freq in range(len(bucket) -1,0,-1):
            for num in bucket[freq]:
                result.append(num)
                if len(result) == k:
                    return result
