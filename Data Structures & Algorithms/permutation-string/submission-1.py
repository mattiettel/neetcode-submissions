class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # --- 0. Edge case: No s1, s2 ---
        if not s1 or not s2:
            return False

        # Pre-sort s1 once
        s1 = sorted(s1)

        # --- 1. Main Loop: O(n) dynamic window to find permutation ---
        l, r = 0, 0
        while l < len(s2):
            # A. Find starting point of possible permutation
            if s2[l] not in s1:
                l += 1
                continue
            
            # B. Letter contained - start counting
            # Set r to start only if it was not checked yet
            if l > r:
                r = l

            # C. Iterate until len(s1) is reached and prevent out-of-bounds
            while r < len(s2) and s2[r] in s1:
                # Count until end is reached
                if (r-l+1) < len(s1):
                    r += 1
                    continue
                else:
                    # D. Check if substring is permutation
                    if sorted(s2[l:r+1]) == s1:
                        return True
                    break
                    # Continue with next l and break while
            l += 1

        # --- 2. Full string checked - no permutation found ---
        return False