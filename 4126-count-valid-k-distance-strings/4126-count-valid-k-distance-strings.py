class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        ans = 1
        
        x = 1
        while x <= k:
            ans = (ans * 26) % MOD
            x += 1
        
        x = 1
        while x <= n-k:
            ans = (ans * 25) % MOD
            x += 1
        
        return ans