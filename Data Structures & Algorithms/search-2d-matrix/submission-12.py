class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #since it is sorted ascendingly, 
        #we just need to do a binary search that remaps what my middle is 
        left = 0
        right = len(matrix) * len(matrix[0]) - 1
        row_len = len(matrix[0])
        print(matrix)

        #is row first then column so the number % row length which is len(matrix[0])
        #so i floor divide first, then remainder it -1 
        while left <= right: 
            middle = (right - left) // 2 + left
            row_pos = middle // row_len
            col_pos = middle % row_len

            print(matrix[row_pos][col_pos])
            if matrix[row_pos][col_pos] == target:
                return True
            elif matrix[row_pos][col_pos] < target:
                left = middle + 1
            else:
                right = middle - 1


        return False
        
        