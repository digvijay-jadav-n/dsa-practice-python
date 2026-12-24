class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0 #current consecutive count
        prev_count = 0 #previous consecutive count
        for i in range(len(nums)):
            if nums[i] == 1: #if 1 occurs then incr count by 1
                count += 1
            elif nums[i] == 0: #if 0 occurs then store consecutive count to previous first then make count 0
                prev_count = max(prev_count,count)
                count = 0
        return max(count,prev_count)
