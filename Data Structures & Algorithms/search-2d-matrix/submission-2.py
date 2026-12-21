class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowL, rowR = 0, len(matrix) - 1
        while rowL <= rowR:
            midRow = (rowL + rowR) // 2
            # print(midRow)
            if target < matrix[midRow][0]:
                rowR = midRow - 1
            elif target > matrix[midRow][-1]:
                rowL = midRow + 1
            else:
                # print(midRow)
                l, r = 0, len(matrix[midRow]) - 1
                while l <= r:
                    mid = ( l+r ) //2
                    if target < matrix[midRow][mid]:
                        r = mid - 1
                    elif target > matrix[midRow][mid]:
                        l = mid + 1
                    else:
                        return True
                return False
        return False


        # When a 2D matrix is treated like a single giant array,
        #   row     = number // len(column)
        #   column  = number  % len(column)