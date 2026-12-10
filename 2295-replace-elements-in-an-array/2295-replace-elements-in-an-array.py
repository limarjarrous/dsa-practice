class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {num: i for i, num in enumerate(nums)}

        for x, y in operations:
            d[y] = d[x]
            del d[x]
        
        return [val for val, i in sorted(d.items(), key=lambda item: item[1])]