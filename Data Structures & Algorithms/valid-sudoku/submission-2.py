class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # BF approach
        # for r in range(9):
        #     seen = set()
        #     for c in range(9):
        #         v = board[r][c]
        #         if v != ".":
        #             if v in seen: return False
        #             seen.add(v)
        # for c in range(9):
        #     seen = set()
        #     for r in range(9):
        #         v = board[r][c]
        #         if v != ".":
        #             if v in seen: return False
        #             seen.add(v)
        # for br in range(0, 9, 3):
        #     for bc in range(0, 9, 3):
        #         seen = set()
        #         for r in range(br, br + 3):
        #             for c in range(bc, bc + 3):
        #                 v = board[r][c]
        #                 if v != ".":
        #                     if v in seen: return False
        #                     seen.add(v)
        # return True

        rows = []
        cols = []
        boxes = []
        for i in range(9):
            rows.append(set())
            cols.append(set())
            boxes.append(set())

        for r in range(9):
            for c in range(9):
                value = board[r][c]
                if value == ".":
                    continue

                box_index = (r // 3) * 3 + (c // 3)

                if value in rows[r] or value in cols[c] or value in boxes[box_index]:
                    return False

                rows[r].add(value)
                cols[c].add(value)
                boxes[box_index].add(value)

        return True