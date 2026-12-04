class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes = defaultdict(set)

        for i in range(9):
            row_seen = set()
            col_seen = set()

            for j in range(9):
                row_val = board[i][j]

                if row_val != ".":
                    if row_val in row_seen:
                        return False
                    row_seen.add(row_val)

                col_val = board[j][i]

                if col_val != ".":
                    if col_val in col_seen:
                        return False
                    col_seen.add(col_val)
                if board[i][j]!=".":
                    if board[i][j] in boxes[(i // 3, j // 3)]:
                        return False
                    boxes[(i//3,j//3)].add(board[i][j])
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