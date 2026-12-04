class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # Kadane's Algo
        
        res = float("-inf")
        curr_sum = 0
        
        for num in nums:
            curr_sum += num
            res = max(res, curr_sum)
            if curr_sum <= 0:
                curr_sum = 0
        
        return res