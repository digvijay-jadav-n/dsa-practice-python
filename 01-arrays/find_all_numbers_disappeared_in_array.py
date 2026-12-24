class Solution:

  #Approach: Brute-Force
  #Time-Complexity: O(n^2)
    def findDisappearedNumbers_brute_force(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = []

        for i in range(1, n + 1):
            if i not in nums:
                ans.append(i)

        return ans

  #Approach: Using set
  #Time-Complexity: O(n)
    def findDisappearedNumbers_set(self, nums: list[int]) -> list[int]:
        n = len(nums)
        nums = set(nums)
        ans = []

        for i in range(1, n + 1):
            if i not in nums:
                ans.append(i)

        return ans
