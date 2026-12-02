class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        graph = [[] for _ in range(n)]
        for u, v in pairs:
            graph[u].append(v)
            graph[v].append(u)
        
        answer = [''] * n
        visited = [False] * n

        def dfs(node):
            visited[node] = True
            indices.append(node)
            chars.append(s[node])

            for neighbor in graph[node]:
                if not visited[neighbor]:
                    dfs(neighbor)

        for i in range(len(s)):
            if not visited[i]:
                indices = []
                chars = []

                dfs(i)
                
                indices.sort()
                chars.sort()
                for index, char in zip(indices, chars):
                    answer[index] = char
        
        return ''.join(answer)