class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        ch = ord('a')

        for x in s:
            if x.isdigit():
                new_ch = chr(ch + int(x) + ord('a'))
                res.append(new_ch)
            else:
                ch = ord(x) - ord('a')
                res.append(x)
        
        return ''.join(res)