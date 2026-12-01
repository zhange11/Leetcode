class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        flag = [False]
        row, col = len(board), len(board[0])
        directions = [(1,0), (-1,0), (0,-1), (0,1)]
        seen = set()

        def dfs(i, j, index):
            if index == len(word):
                flag[0] = True 
                return 

            if i < 0 or i >= row or j < 0  or j >= col or board[i][j]!= word[index] or (i,j) in seen:
                return 
            
            seen.add((i,j))
            
            for dx, dy in directions:
                dfs(i+dx, j+dy, index+1)
            
            seen.discard((i,j))
                
                
        for i in range(row):
            for j in range(col):
                if board[i][j] == word[0]:
                    dfs(i,j,0)
                if flag[0] == True:
                    return True
        
        return flag[0]
      