class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes = defaultdict(set)

        for i in range(9):
            row_set=set()
            
            for j in range(9):
                if board[i][j]==".":
                    continue
                if board[i][j] in row_set:
                    return False
                row_set.add(board[i][j])
            
        for j in range(9):
            col_set=set()
            for i in range(9):
                if board[i][j]==".":
                    continue
                if board[i][j] in col_set:
                    return False
                col_set.add(board[i][j])
        for square in range(9):
            seen=set()
            for i in range(3):
                for j in range(3):
                    row=(square//3)*3+i
                    col=(square%3)*3+j
                    if board[row][col]==".":
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])
        return True


                    

        # for row in board:
        #     for i in row:
        #         if i==".":
        #             continue
        #         if i in row_seen:
        #             return False
        #         else :
        #             row_seen.add(i)
        # for col in range(9):
        #     for i in range(9):
        #         value=board[i][col]
        #         if value in col_seen:
        #             return False
        #         else:
        #             col_seen.add(i)