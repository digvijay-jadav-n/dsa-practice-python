class Solution:

# Approach 1: Brute Force (While Loop)
# Time Complexity: O(n²)
# Space Complexity: O(1)

  def moveZeroesWhile(self, nums: list[int]) -> None:
      count = 0
  
      while 0 in nums:
          count += 1
          nums.remove(0)
  
      while count > 0:
          nums.append(0)
          count -= 1
  
  
  # Approach 2: Optimized (Two Pointers)
  # Time Complexity: O(n)
  # Space Complexity: O(1)
  
  def moveZeroes(self, nums: list[int]) -> None:
      k = 0
  
      for i in range(len(nums)):
          if nums[i] != 0:
              if k != i:
                  nums[k], nums[i] = nums[i], nums[k]
              k += 1
