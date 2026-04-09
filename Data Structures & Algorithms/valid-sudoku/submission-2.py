class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            map_row={}
            map_c={}

            for j in range(len(board)):
                if board[i][j]!=".":
                    if board[i][j] not in map_row:
                        map_row[board[i][j]]=1
                    else:
                        return False
                if board[j][i]!=".":
                    if board[j][i] not in map_c:
                        map_c[board[j][i]]=1
                    else:
                        return False
        for i in range(0,9,3):
            for j in range(0,9,3):
                map={}
                for k in range(3):
                    for l in range(3):
                        if board[i+k][j+l] !=".":
                            if board[i+k][j+l] not in map:
                                map[board[i+k][j+l]]=1
                            else:
                                return False



        return True



