class Solution:

    # Approach 1: Linear Search — O(n)
    def searchInsert_linear(self, nums: list[int], target: int) -> int:

        for ind, val in enumerate(nums):
            if target <= val:
                return ind
              return len(nums)

    # Approach 2: Binary Search — O(log n)
    def searchInsert_binary(self, nums: list[int], target: int) -> int:

        low = 0
        high = len(nums) - 1

        while low <= high:

            mid = low + (high - low) // 2

            if target > nums[mid]:
                low = mid + 1
            elif target < nums[mid]:
                high = mid - 1
            else:
                return mid

        return low
