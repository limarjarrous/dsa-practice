class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        directions = [(-1,0),(1,0),(0,-1),(0,1)]


        def dfs(x, y, index):
            if not 0 <= x < rows or not 0 <= y < cols or board[x][y] != word[index]:
                return False
            
            if index == len(word)-1:
                return True
            
            temp = board[x][y]
            board[x][y] = "#"


            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if dfs(nx, ny, index + 1):
                    board[x][y] = temp
                    return True

            board[x][y] = temp

            return False


        index = 0
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[index]:
                    if dfs(r, c, index):
                        return True
        
        return False