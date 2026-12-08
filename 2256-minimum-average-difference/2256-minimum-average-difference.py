class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        ans = float("inf")
        prefix = [0] * (n + 1)
        index = 0

        for i, num in enumerate(nums):
            prefix[i + 1] = prefix[i] + num
        
        for i, num in enumerate(nums):
            left_sum = prefix[i + 1] - prefix[0]
            left_len = i + 1
            if i == n - 1:
                right_sum = 0
                right_len = 1
            else:
                right_sum = prefix[-1] - prefix[i + 1]
                right_len = n - i - 1
            
            res = abs((left_sum // left_len) - (right_sum // right_len))

            if res < ans:
                ans = res
                index = i
        return index
        