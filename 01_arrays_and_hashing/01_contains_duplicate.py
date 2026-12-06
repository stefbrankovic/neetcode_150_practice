"""
01 Arays & Hashing - 1. Contains Duplicate
"""

class Solution:
    # Using the Hashset strucutre to store all unique values
    def hasDuplicate(self, nums: List[int]) -> bool:    
        a = set(nums)
        if len(a) == len(nums):
            return False
        else:
            return True