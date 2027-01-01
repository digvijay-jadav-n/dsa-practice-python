class Solution:

# Approach 1: Brute Force
# Time Complexity: O(n²)
# Space Complexity: O(1)

  def containsDuplicate_brute_force(self, nums: list[int]) -> bool:
      for i in range(len(nums)):
          for j in range(i + 1, len(nums)):
              if nums[i] == nums[j]:
                  return True
      return False
  
  
  # Approach 2: Dictionary
  # Time Complexity: O(n) average
  # Space Complexity: O(n)
  
  def containsDuplicate_dictionary(self, nums: list[int]) -> bool:
      res_dict = {}
  
      for i in range(len(nums)):
          if nums[i] in res_dict:
              return True
          else:
              res_dict[nums[i]] = i
  
      return False
  
  
  # Approach 3: Set (Optimized)
  # Time Complexity: O(n) average
  # Space Complexity: O(n)
  
  def containsDuplicate_set(self, nums: list[int]) -> bool:
      res_set = set()
  
      for i in nums:
          if i in res_set:
              return True
          res_set.add(i)
  
      return False
