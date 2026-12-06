class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        nums = set(nums)
        for num in nums:
            x = num
            rev = 0
            while x:
                rev *= 10
                rev += x % 10
                x //= 10

            if rev not in nums:
                return num
        
        return -1