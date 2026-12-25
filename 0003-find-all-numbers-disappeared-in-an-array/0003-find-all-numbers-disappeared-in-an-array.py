class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        lst = [0] * n

        for num in nums:
            lst[num-1] = 1
        
        return [i+1 for i in range(len(lst)) if not lst[i]]    