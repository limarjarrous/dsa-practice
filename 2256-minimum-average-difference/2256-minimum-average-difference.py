class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        ans = float("inf")
        index = 0
        total = sum(nums)
        left_sum = 0

        for i, num in enumerate(nums):
            left_sum += num
            right_sum = total - left_sum
            
            left_avg = left_sum // (i + 1)
            right_avg = right_sum // (n - i - 1) if i < n - 1 else 0 
            
            diff = abs(left_avg - right_avg)

            if diff < ans:
                ans = diff
                index = i
        
        return index