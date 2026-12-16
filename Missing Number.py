#Given an array nums containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array.

class Solution(object):
    def missingNumber(self, nums):
        n=len(nums)
        nums.sort()
        for i in range(n):
            if nums[i]!=i:
                return i
        return n