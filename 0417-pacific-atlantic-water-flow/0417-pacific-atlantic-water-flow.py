class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        rows = len(heights)
        cols = len(heights[0])
        pacific = set()
        atlantic = set()

        directions = [(-1, 0), (1, 0) , (0, -1), (0, 1)]

        def dfs(x: int, y: int, visited: set):
            visited.add((x, y))

            for r, c in directions:
                nx, ny = x + r, y + c
                if 0 <= nx < rows and 0 <= ny < cols and (nx, ny) not in visited:
                    if heights[nx][ny] >= heights[x][y]:
                        dfs(nx, ny, visited)
        

        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols - 1, atlantic)

        for c in range(cols):
            dfs(0, c, pacific)
            dfs(rows - 1, c, atlantic)

        result = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in pacific and (r, c) in atlantic:
                    result.append([r, c])
        
        return result