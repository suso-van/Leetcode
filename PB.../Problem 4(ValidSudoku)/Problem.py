class Solution(object):
    def isValidSudoku(self, board):
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = {}   

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                box_key = (r // 3, c // 3)
                if (val in rows[r] or val in cols[c]
                        or val in boxes.setdefault(box_key, set())):
                    return False
                rows[r].add(val)
                cols[c].add(val)
                boxes[box_key].add(val)
        return True 
