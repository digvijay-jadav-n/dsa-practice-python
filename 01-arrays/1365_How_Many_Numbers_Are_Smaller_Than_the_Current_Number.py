class Solution:
    # Approach 1: Brute Force
    # Time Complexity: O(n²)
    # Space Complexity: O(n)
    def smallerNumbersThanCurrent_bruteforce(self, nums: list[int]) -> list[int]:
        ans = []
        for i in range(len(nums)):
            count = 0
            for j in range(len(nums)):
                if (nums[j] < nums[i]) and (j != i):
                    count +=1 
            ans.append(count)
        return ans

    # Approach 2: Sorting + Hash Map
    # Time Complexity: O(n log n)
    # Space Complexity: O(n)
    def smallerNumbersThanCurrent_optimised(self, nums: list[int]) -> list[int]:
        nums1 = sorted(nums)
        count_dict = {}
        ans = []
        for i in range(len(nums1)):
            if nums1[i] not in count_dict:
                count_dict[nums1[i]] = i
        for i in nums:
            ans.append(count_dict[i])
        return ans
