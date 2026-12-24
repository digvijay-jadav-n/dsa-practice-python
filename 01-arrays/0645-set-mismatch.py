class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
    
            n = len(nums)
            
    
            expected_sum = n * (n + 1) // 2
            actual_sum = sum(nums)
    
            diff = actual_sum - expected_sum
    
            seen = set()

            for num in nums:
                if num in seen:
                     duplicate = num
                else:
                     seen.add(num)

            missing = duplicate - diff

            return [duplicate,missing]
