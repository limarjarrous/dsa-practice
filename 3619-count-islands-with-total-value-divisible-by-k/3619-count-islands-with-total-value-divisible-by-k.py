class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        area = 0

        def dfs(x, y):
            nonlocal area
            
            if not 0 <= x < m or not 0 <= y < n or not grid[x][y]:
                return
            
            area += grid[x][y]
            grid[x][y] = 0

            dfs(x+1, y)
            dfs(x, y+1)
            dfs(x-1, y)
            dfs(x, y-1)
            
            return 


        counter = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] > 0:
                    area = 0
                    dfs(i, j)

                    if area % k == 0:
                        counter += 1

        return counter

        