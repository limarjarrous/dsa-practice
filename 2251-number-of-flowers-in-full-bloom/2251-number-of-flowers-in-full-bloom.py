class Solution:
    def fullBloomFlowers(self, flowers: list[list[int]], people: list[int]) -> list[int]:
        '''
        inf = float('inf')
        heapq.heapify(flowers)
        
        people_heap = [(val, i) for i, val in enumerate(people)]
        heapq.heapify(people_heap)

        end_heap = []
        ans = [0] * len(people)
        blooming = 0
        time = 1

        while people_heap and time != inf:
            while flowers and flowers[0][0] == time:
                start, end = heapq.heappop(flowers)
                heapq.heappush(end_heap, end)
                blooming += 1

            while people_heap and people_heap[0][0] == time:
                person, idx = heapq.heappop(people_heap)
                ans[idx] = blooming

            while end_heap and end_heap[0] == time:
                heapq.heappop(end_heap)
                blooming -= 1

            next_end = end_heap[0] if end_heap else inf
            next_flower = flowers[0][0] if flowers else inf
            next_person = people_heap[0][0] if people_heap else inf
            time = min(next_flower, next_end, next_person)
            
        return ans
        '''

        starts = sorted(s for s, _ in flowers)
        ends = sorted(e for _, e in flowers)

        res = []
        for t in people:
            bloomed = bisect_right(starts, t)
            died = bisect_left(ends, t)
            res.append(bloomed - died)
        
        return res