class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = set()
        dct_col = {i: [] for i in range(9)}
        box_dct = {(i,z): [] for i in range(3) for z in range(3)}
        for index, rownumber in enumerate(board):
            # row check
            for ch_index, rowelem in enumerate(rownumber):
                if rowelem != "." and rowelem in row:
                    return False 
                row.add(rowelem)
            

            # col check
                if (rowelem not in dct_col[ch_index]) and rowelem != ".":
                    dct_col[ch_index].append(rowelem)
                elif rowelem in dct_col[ch_index]:
                    return False
                

                # box check
                box_row =  index // 3
                box_col = ch_index // 3
                tuplebox = (box_row,box_col)
                if rowelem in box_dct[tuplebox]:
                    return False
                if rowelem != ".":
                    box_dct[tuplebox].append(rowelem)
            row.clear()
        return True  