class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # Target out of bounds
        if target < matrix[0][0] or target > matrix[-1][-1]:
            return False

        # --- 1. Rows ---
        t, b = 0, len(matrix) - 1
        row = -1

        while t <= b:
            i = t + (b-t) // 2
            # A. Target in row - end
            if target >= matrix[i][0] and target <= matrix[i][-1]:
                row = i
                break
            # B. Target below - lower b
            elif target < matrix[i][0]:
                b = i - 1
            # C. Target above - raise t
            else:
                t = i + 1
        
        # --- 2. Cols ---
        l, r = 0, len(matrix[0]) - 1
        col = -1

        while l <= r:
            i = l + (r-l) // 2
            # A. Target found
            if target == matrix[row][i]:
                col = i
                break
            # B. Target below - lower r
            elif target < matrix[row][i]:
                r = i - 1
            # C. Target above - raise l
            else:
                l = i + 1

        # --- 3. Return True if idx found ---
        if col != -1 and row != -1:
            return True
        else:
            return False