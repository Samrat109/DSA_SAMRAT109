#You are given an integer array nums. You are initially positioned at the array's first index, 
# and each element in the array represents your maximum jump length at that position.
#Return true if you can reach the last index, or false otherwise.

class Solution(object):
    def canJump(self, nums):
        left = 0

        for i in range(len(nums)):

            if i > left:
                return False

            left = max(left, i + nums[i])

        return True