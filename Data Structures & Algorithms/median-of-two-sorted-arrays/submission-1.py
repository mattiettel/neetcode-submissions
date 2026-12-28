class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        # --- 1. Name `A` the shorter array ---
        A = nums1 if len(nums1) <= len(nums2) else nums2
        B = nums2 if len(nums1) <= len(nums2) else nums1

        # --- 2. Set pointers ---
        l, r = 0, len(A)-1
        h = (len(A) + len(B)) // 2
            
        # --- 3. Main Loop: Find median ---
        while 1:
            # A. Set partitions
            i = l + (r-l) // 2
            # Reduce 2 as j refers to the index - and we consider two arrays
            j = h - i - 2

            # B. Determine start/end of partitions
            # Use +/- infty to prevent edge cases
            A_left = A[i] if i >= 0 else float("-infinity")
            A_right = A[i+1] if (i+1) < len(A) else float("infinity")            
            B_left = B[j] if j >= 0 else float("-infinity")
            B_right = B[j+1] if (j+1) < len(B) else float("infinity")

            # C. Check if the partition is correct
            # That is the case, if the next element of the other array is larger each
            if A_left <= B_right and B_left <= A_right:
                # C1: Odd numbers
                if (len(A) + len(B)) % 2:
                    return min(A_right, B_right)
                # C2: Even numbers
                else:
                    return (max(A_left, B_left) + min(A_right, B_right)) / 2

            # Left A too large - reduce center
            elif A_left > B_right:
                r = i - 1
            # Left B too large - increase counter
            else:
                l = i + 1

        return -1