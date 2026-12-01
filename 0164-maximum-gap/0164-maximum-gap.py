class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        
        heapq.heapify(nums)
        last = -1
        gap = 0

        while nums:
            if last == -1:
                last = heapq.heappop(nums)
            else:
                val = heapq.heappop(nums)
                if val - last > gap:
                    gap = val - last
                last = val
        return gap