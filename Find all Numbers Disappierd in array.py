#Given an array nums of n integers where nums[i] is in the range [1, n], 
# return an array of all the integers in the range [1, n] that do not appear in nums.

class Solution(object):
    def findDisappearedNumbers(self, nums):
    
        l = []
        s = set(nums)
        n = len(nums) + 1

        for i in range(1, n):
            if i not in s:
                l.append(i)

        return l