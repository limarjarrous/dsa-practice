class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        d = Counter(words)

        heap = [(-freq, word) for word, freq in d.items()]
        heapq.heapify(heap)
        
        res = []
        for _ in range(k):
            freq, word = heapq.heappop(heap)
            res.append(word)
        
        return res