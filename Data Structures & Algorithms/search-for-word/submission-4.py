class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r, c, i):
            if board[r][c] != word[i]:
                return

            if i == len(word) - 1:
                return True
            
            tmp, board[r][c] = board[r][c], "x"
            directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
            found = False
            
            for direction in directions:
                row, col = direction
                
                if 0 <= r + row < rows and 0 <= c + col < cols:
                    if board[r + row][c + col] == word[i + 1]:
                        found = dfs(r + row, c + col, i + 1)

                if found:
                    return True

            board[r][c] = tmp            
            return False

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0]:
                    found = dfs(i, j, 0)

                    if found:
                        return True
        
        return False