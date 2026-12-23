#You are given an integer array nums. 
# The range of a subarray of nums is the difference between the largest and smallest element in the subarray.
#Return the sum of all subarray ranges of nums.
#A subarray is a contiguous non-empty sequence of elements within an array.

class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)

        def sumSubarrayMax():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (
                    i == n or nums[stack[-1]] < nums[i]
                ):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    total += nums[mid] * (mid - left) * (right - mid)

                stack.append(i)

            return total

        def sumSubarrayMin():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (
                    i == n or nums[stack[-1]] > nums[i]
                ):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    total += nums[mid] * (mid - left) * (right - mid)

                stack.append(i)

            return total

        return sumSubarrayMax() - sumSubarrayMin()