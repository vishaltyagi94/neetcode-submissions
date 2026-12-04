class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0]*9
        cols = [0]*9
        box = [0]*9

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                
                val = int(val) - 1
                print("val", val)
                
                if (1 << val) & rows[r]:
                    print(1 << val)
                    return False
                if (1 << val) & cols[c]:
                    return False
                if (1 << val) & box[((r // 3)*3 + (c // 3))]:
                    return False
                
                rows[r] |= (1 << val)
                cols[c] |= (1 << val)
                box[((r //3)*3 + c //3)] |= (1 << val)

        return True
                    




        # rows = defaultdict(set)
        # cols = defaultdict(set)
        # box = defaultdict(set)
        # for r in range(9):
        #     for c in range(9):
        #         val = board[r][c]
        #         if val == ".":
        #             continue
        #         if (val in rows[r] or val in cols[c] or val in box[(r // 3, c // 3)]):
        #             return False
        #         rows[r].add(val)
        #         cols[c].add(val)
        #         box[(r // 3, c // 3)].add(val)
        # return True
        
        
        
        
        
        
        
        
        # column = {}
        # # print(column)
        # box = {}
        # print(box)
        # # print(board[:,0])
        # for row in board:
        #     r = list(filter(lambda x: x != ".", row))
        #     # print(r)
        #     # print(set(r))
        #     # print(set(row))
        #     # print(row)
        #     # print(r)
        #     # print(set(row))
        #     check = len(r)
        #     if check < 9:
        #         check = check+1

        #     if check > len(set(row)):
        #         # print("row")
        #         return False
        #     # column[i]
        # row_idx, col_idx = 0,0
        # while(col_idx<9 and row_idx<9):
        #     # column = {}
        #     element = board[row_idx][col_idx]
        #     box_id = (row_idx // 3, col_idx // 3)
        #     if box_id not in box:
        #         box[box_id] = {}
        #     if element!=".":
        #         if element in column or element in box[box_id]:
        #             # print("column")
        #             # print("box")
        #             return False
        #         else:
        #             # if col_idx == 3 and row_idx==3:
        #                 # print(element)
        #                 # print(column)
        #             column[element] = 1
        #             box[box_id][element] = 1
        #     row_idx += 1
        #     if row_idx == 9:
        #         col_idx += 1
        #         column = {}
        #         row_idx = 0
        # # print(box)
        # return True
            
            
            
        

        
        