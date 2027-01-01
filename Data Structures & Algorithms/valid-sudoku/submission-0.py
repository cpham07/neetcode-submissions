from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # row check
        for i in range(len(board)):
            rowSeen = set()
            for j in range(len(board)):
                if board[i][j] == ".":
                    continue
                if board[i][j] not in rowSeen:
                    rowSeen.add(board[i][j])
                else:
                    return False
        # column check
        for i in range(len(board)):
            columnSeen = set()
            for j in range(len(board)):
                if board[j][i] == ".":
                    continue
                if board[j][i] not in columnSeen:
                    columnSeen.add(board[j][i])
                else:
                    return False
        # box check
        hashCheck = defaultdict(set)
        for i in range(len(board)):
            for j in range(len(board)):
                if board[i][j] == ".":
                    continue
                if board[i][j] not in hashCheck[(i // 3, j // 3)]:
                    hashCheck[(i // 3, j // 3)].add(board[i][j])
                else:
                    return False
        return True




        




        