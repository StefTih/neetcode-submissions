class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for line in board:
            values = []
            for i in line:
                if i != ".":
                    if i not in values:
                        values.append(i)
                    else:
                        return False
            # setValues = set(values)
            # if len(setValues) != len(values):
            #     return False
        
        col={}
        for i in range(len(board)):
            col[i] = []
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] != ".":
                    if board[i][j] not in col[j]:
                        col[j].append(board[i][j])
                    else:
                        return False
        # for i in range(len(board)):
        #     setValues = set(col[i])
        #     if len(setValues) != len(col[i]):
        #         return False
        
        box = {}
        for i in range(len(board)):
            for j in range(len(board[i])):
                box[str(i//3)+","+str(j//3)] = []
        boxCounter = ""
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] != ".":
                    boxCounter = str(i//3)+","+str(j//3)
                    if board[i][j] not in box[boxCounter]:
                        box[boxCounter].append(board[i][j])
                    else:
                        return False
        
        # for miniBox in box.values:
        #     setMiniBox = set(miniBox)
        #     if setMiniBox != miniBox:
        #         return False
        
        return True




                