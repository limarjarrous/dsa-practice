class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        for left in range(n):
            mn, mx = inf, -inf
            for right in range(left, n):
                mx = max(mx, nums[right])
                mn = min(mn, nums[right])
                ans += mx - mn
        return ans