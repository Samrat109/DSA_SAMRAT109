#Given two strings s and t of lengths m and n respectively,
# return the minimum window substring of s such that every character in t (including duplicates) is included in the window.
# If there is no such substring, return the empty string "".
#The testcases will be generated such that the answer is unique.
 
class Solution(object):
    def minWindow(self, s, t):
        if len(t) > len(s):
            return ""

        from collections import Counter

        target = Counter(t)
        window = {}

        left = 0
        min_len = float('inf')
        start = 0

        have = 0
        need = len(target)

        for right in range(len(s)):

            char = s[right]
            window[char] = window.get(char, 0) + 1

            # Check whether current character satisfies requirement
            if char in target and window[char] == target[char]:
                have += 1

            # When all required characters are found
            while have == need:

                # Update minimum window
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                # Shrink window
                left_char = s[left]
                window[left_char] -= 1

                if left_char in target and window[left_char] < target[left_char]:
                    have -= 1

                left += 1

        if min_len == float('inf'):
            return ""

        return s[start:start + min_len]