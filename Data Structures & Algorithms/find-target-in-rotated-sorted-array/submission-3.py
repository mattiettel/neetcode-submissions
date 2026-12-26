class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l, r = 0, len(nums)-1

        while l <= r:
            m = l + (r-l)//2
            print(f"{m=}: Checking {nums[l:r+1]}")
            # --- 1. Check if found ---
            if nums[m] == target:
                return m

            # --- 2. Find inflection point ---
            # A. Right
            if nums[r] < nums[m]:
                # A1: `target` in Right
                if target <= nums[r]:
                    l = m + 1
                # A2: `target` in Left
                else:
                    # Between (r,m)
                    if target > nums[m]:
                        l = m + 1
                    else:
                        r = m - 1
            # B. Left
            else:
                if target > nums[m] and target <= nums[r]:
                    if target <= nums[r]:
                        l = m + 1
                    # Between (m,l)
                    else:
                        r = m - 1
                # B2: `target` in Left
                else:
                    r = m - 1

        # --- 3. Not found ---
        return -1