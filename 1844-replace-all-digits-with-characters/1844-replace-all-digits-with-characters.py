class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        res = list(s)
        ch = ord('a')

        for i in range(1, n, 2):
            ch = ord(s[i - 1]) - ord('a')
            new_ch = chr(ch + int(s[i]) + ord('a'))
            res[i] = new_ch
            
        return ''.join(res)