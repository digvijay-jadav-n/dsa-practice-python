class Solution:
"""
        LeetCode Problem 1929: Concatenation of Array

        Approach:
        Concatenate the given array with itself.

        Time Complexity: O(n)
        Space Complexity: O(n)
        """
    def getConcatenation(self, nums: list[int]) -> list[int]:
        ans = nums[:]
        ans.extend(nums)
        return ans
