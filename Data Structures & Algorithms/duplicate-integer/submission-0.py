class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        import numpy as np

        # --- 1. Check singularity ---
        if len(nums) <= 1:
            return False
        # --- 2. Sort array ---
        else:
            nums_sorted = np.sort(nums)

            # --- 3. Check ascendingly ---
            for i in range(len(nums_sorted)):
                if i == 0:
                    continue
                else:
                    prev = nums_sorted[i-1]
                    num = nums_sorted[i]
                    if prev == num:
                        return True

        return False