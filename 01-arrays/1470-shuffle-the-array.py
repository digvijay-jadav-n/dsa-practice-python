from typing import List

class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        """
        LeetCode 1470: Shuffle the Array

        Approach:
        1. Divide the array into two halves.
        2. Append elements alternately from both halves.

        Time Complexity: O(n)
        Space Complexity: O(n)
        """

        nums1 = nums[:n]
        nums2 = nums[n:]
        nums3 = []

        for i in range(n):
            nums3.append(nums1[i])
            nums3.append(nums2[i])

        return nums3
