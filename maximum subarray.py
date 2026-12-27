#Given an integer array nums, find the subarray with the largest sum, and return its sum.

class Solution(object):
    def maxSubArray(self, nums):
         current_sum=nums[0]
         max_sum=nums[0]

         for i in range(1, len(nums)):

            #staring new subarray and extend previous sub array
            current_sum=max(nums[i], current_sum+nums[i])

            max_sum=max(max_sum, current_sum)

         return max_sum

    #time complexity: O(n)
    #space Complexity: O(1)