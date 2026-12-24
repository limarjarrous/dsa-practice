class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n < 2:
            return n
        
        cnt = 1
        i = 2
        while i * i <= n:
            cnt += 1
            i += 1
        
        return cnt