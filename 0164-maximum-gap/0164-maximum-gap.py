class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        heapq.heapify(nums)
        last = heapq.heappop(nums)
        gap = 0

        while nums:
            val = heapq.heappop(nums)
            if val - last > gap:
                gap = val - last
            last = val
        
        return gap