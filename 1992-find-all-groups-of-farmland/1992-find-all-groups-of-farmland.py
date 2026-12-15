class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])
        res = []

        for i in range(m):
            for j in range(n):
                no_top = (i == 0 or land[i-1][j] == 0)
                no_left = (j == 0 or land[i][j-1] == 0)
                
                if land[i][j] and no_top and no_left:
                    r = i
                    c = j
                    while r + 1 < m and land[r + 1][c]:
                        r += 1
                    while c + 1 < n and land[r][c + 1]:
                        c += 1

                    res.append([i, j, r, c])
        return res