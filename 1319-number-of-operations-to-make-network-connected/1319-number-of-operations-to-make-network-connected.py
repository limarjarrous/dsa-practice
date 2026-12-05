class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        if len(connections) < n-1:
            return -1
        
        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            root_x, root_y = find(x), find(y)
            if root_x == root_y:
                return 0
            
            if size[root_x] >= size[root_y]:
                parent[root_y] = root_x
                size[root_x] += size[root_y]
            else:
                parent[root_x] = root_y
                size[root_y] += size[root_x]
            return 1


        components = n
        for u, v in connections:
            components -= union(u, v)
        
        return components - 1

