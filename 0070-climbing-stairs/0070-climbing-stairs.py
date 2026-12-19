class Solution:
    def climbStairs(self, n: int) -> int:
        mem = {}

        def dp(n):
            if n <= 3:
                return max(n, 0)

            if n in mem:
                return mem[n]
            
            mem[n] = dp(n-1) + dp(n-2)
            return mem[n]

        return dp(n)