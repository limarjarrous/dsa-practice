class Solution:
    def rob(self, nums: list[int]) -> int:
        # Time Complexity: O(N)
        # Space Complexity: O(N)

        memo = {}

        def dp(index):
            if index >= len(nums):
                return 0
            if index in memo:
                return memo[index]
            
            memo[index] = max(dp(index + 1), nums[index] + dp(index + 2))
            
            return memo[index]
        
        return dp(0)