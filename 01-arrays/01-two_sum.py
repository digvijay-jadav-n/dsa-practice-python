from typing import List


class Solution:

    # Approach 1: Brute Force - O(n²)
    def twoSum_brute_force(self, nums: List[int], target: int) -> List[int]:
       for i in range(len(nums)):
            for j in range(len(nums)):
                if (nums[i] + nums[j] == target and i != j):
                    return [i,j]


    # Approach 2: List Search - O(n²)
    def twoSum_list_search(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            req = target - nums[i]
            if (req in nums and nums.index(req) != i):
                return [i, nums.index(req)]


    # Approach 3: Optimized - O(n)
    def twoSum_optimized(self, nums: List[int], target: int) -> List[int]:
        ind_dict = {}
        for i, num in enumerate(nums):
            req = target - num
            if req in ind_dict:
                return [ind_dict[req], i]
            else:
                ind_dict[num] = i
