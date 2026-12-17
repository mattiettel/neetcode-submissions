class Solution:
    def trap(self, height: List[int]) -> int:
        
        # --- 1. Initialization ---
        if not height:
            return 0

        l, r = 0, len(height) - 1
        max_l, max_r = height[l], height[r]
        is_left = max_l < max_r
        rain = 0

        # --- 2. Main Loop ---
        while l < r:
            # A. Add water at pointer of bottleneck (min wall)
            if is_left:
                rain += max(0, max_l - height[l])
            else:
                rain += max(0, max_r - height[r])

            # B. Update smaller pointer
            if max_l < max_r:
                l += 1
                is_left = True
                max_l = max(max_l, height[l])
            else:
                r -= 1
                is_left = False
                max_r = max(max_r, height[r])


        return rain
