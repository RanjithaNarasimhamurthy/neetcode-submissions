class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols=defaultdict(set)
        rows=defaultdict(set)
        squares=defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c]==".":
                    continue
                if (board[r][c] in rows[r] 
                or board[r][c] in cols[c]
                or board[r][c] in squares[(r//3,c//3)]):
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r//3,c//3)].add(board[r][c])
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