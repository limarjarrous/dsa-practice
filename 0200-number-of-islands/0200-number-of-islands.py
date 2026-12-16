class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R, C = len(grid), len(grid[0])
        directions = [(-1,0), (1,0), (0,-1), (0,1)]

        def dfs(r, c):
            if not 0 <= r < R or not 0 <= c < C:
                return
            if grid[r][c] == "0":
                return

            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r + dr, c + dc)
            
            return
        
        islands = 0
        for i in range(0, R):
            for j in range(0, C):
                if grid[i][j] == "1":
                    print(i,j)
                    islands += 1
                    dfs(i, j)
        
        return islands