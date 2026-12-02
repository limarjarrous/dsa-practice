class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        d = Counter(words)

        pairs = []
        for word, val in d.items():
            pairs.append((-val, word))
        
        pairs.sort()

        res = []
        for i in range(k):
            res.append(pairs[i][1])
        
        return res