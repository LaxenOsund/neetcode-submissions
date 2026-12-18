class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #check for row 
        seen = set()
        for row in range(len(board[0])):
            seen.clear()
            for i in range(len(board[0])):
                if board[row][i] == ".":
                    continue
                elif board[row][i] in seen:
                    return False
                else:
                    seen.add(board[row][i])
        #check in cols
        for col in range(len(board[0])):
            seen.clear()
            for i in range(len(board)):
                if board[i][col] == ".":
                    continue
                elif board[i][col] in seen:
                    return False
                else:
                    seen.add(board[i][col])  
        #check 3x3 boxes
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                seen.clear()
                for row in range(box_row, box_row + 3):
                    for col in range(box_col, box_col + 3):
                        if board[row][col] == ".":
                            continue
                        elif board[row][col] in seen:
                            return False
                        else:
                            seen.add(board[row][col])
        return True

                
                


        
