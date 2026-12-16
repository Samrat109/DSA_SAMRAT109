#Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.

class Solution(object):
    def containsDuplicate(self, nums):
        hash_map= dict()
        for i in nums:
            if i in hash_map:
                return True
            else:
                hash_map[i]=1
        return False