class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        max_prod = float('-inf')
        mem = {}
        
        def dp(i, prod):
            nonlocal max_prod
            
            if i >= n:
                return

            prod *= nums[i]

            if (i, prod) in mem:
                return
            
            mem[(i, prod)] = True

            if prod > max_prod:
                max_prod = prod
            
            dp(i+1, prod)
            dp(i+1, 1)

            return
        
        dp(0, 1)
        return max_prod