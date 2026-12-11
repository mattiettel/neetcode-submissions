class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # --- Inner functions ---
        def check_subboard(subboard: List[str]) -> bool:
            """Check whether row/col/subgrid meets sudoku criteria."""
            valid_digits = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "."]

            # --- 1. Check if only valid digits are contained ---
            if not (set(subboard)).issubset(valid_digits):
                return False
            
            # --- 2. Check uniqueness ---
            tmp_subboard = []
            for i in range(0, 9):
                # Do not check "." as it does not need to be unique
                if subboard[i] == ".":
                    continue
                else:
                    tmp_subboard.append(subboard[i])
            # Test via set whether all elements are unique
            if len(list(set(tmp_subboard))) != len(tmp_subboard):
                return False

            return True
        
        def flatten(arr: List) -> List:
            """Flatten 2d array `arr` into 1d array."""
            return [item for items in arr for item in items]

        # --- Main Code ---

        # --- 1. Handle rows and cols ---
        for i in range(0, 9):
            # A. Rows
            res_rows = check_subboard(flatten(board[i][:]))
            if not res_rows:
                return False
            # B. Cols
            res_cols = check_subboard([board[r][i] for r in range(9)])
            if not res_cols:
                return False
            
        # --- 2. Handle subgrids ---
        for row in [0, 3, 6]:
            for col in [0, 3, 6]:
                subboard = []
                # Flatten subboard
                for i in range(0,3):
                    subboard.append(board[row+i][col:col+3])
                
                res_subboard = check_subboard(flatten(subboard))
                if not res_subboard:
                    return False

        return True
