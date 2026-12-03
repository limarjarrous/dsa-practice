class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        
        def dfs(x, y):
            if not 0 <= x < m or not 0 <= y < n:
                return False
            if grid[x][y] == 1:
                return True
            
            grid[x][y] = 1
            
            up = dfs(x - 1, y)
            down = dfs(x + 1, y)
            left = dfs(x, y - 1)
            right = dfs(x, y + 1)

            return up and down and left and right


        closed_islands = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0 and dfs(i, j):
                    closed_islands += 1
        return closed_islands