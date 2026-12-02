class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def dfs(row, col, i):
            if board[row][col] != word[i]:
                return False

            if i == len(word) - 1:
                return True
            
            found = False
            tmp, board[row][col] = board[row][col], "#"
            for direction in directions:
                r, c = direction

                if 0 <= row + r < rows and 0 <= col + c < cols:
                    if board[row + r][col + c] == word[i + 1]:
                        found = dfs(row + r, col + c, i + 1)
                
                if found:
                    return True
            
            board[row][col] = tmp
            return False



        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0]:
                    output = dfs(i, j, 0)

                    if output:
                        return True
        
        return False