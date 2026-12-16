#You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

#You may assume that each input would have exactly one solution, and you may not use the same element twice.

#You can return the answer in any order.

 class Solution(object):
    def twoSum(self, nums, target):
        hashmap={}
        for i, nums in enumerate(nums):
            complement=target-nums
            if complement in hashmap:
                return [hashmap[complement],i]
            hashmap[nums]=i
        return []