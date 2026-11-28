class Solution:
    def largestGoodInteger(self, num: str) -> str:
        count = 0
        digit = -1
        for i in range(len(num) - 2):
            if num[i] == num[i + 1] == num[i + 2] and int(num[i]) > int(digit):
                digit = num[i]
        
        return digit * 3 if digit != -1 else ""
                