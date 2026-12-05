class Solution:
    def countSubIslands(self, grid1: list[list[int]], grid2: list[list[int]]) -> int:
        m = len(grid1)
        n = len(grid1[0])
        
        def is_sub_island(x, y):
            if not (0 <= x < m and 0 <= y < n) or grid2[x][y] == 0:
                return True
            if grid1[x][y] == 0:
                return False
            
            grid2[x][y] = 0

            right = is_sub_island(x, y + 1)
            left = is_sub_island(x, y - 1)
            down = is_sub_island(x + 1, y)
            up = is_sub_island(x - 1, y)

            return right and left and up and down
        
        sub_islands = 0
        for i in range(m):
            for j in range(n):
                if grid2[i][j] == 1:
                    if is_sub_island(i, j):
                        sub_islands += 1

        return sub_islands