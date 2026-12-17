class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        # --- 0. Invalid Edge Case ---
        if not heights or len(heights) < 2:
            return 0

        max_area = 0
        # --- 1. Main Loop: Two pointers left, right for O(n) ---
        l, r = 0, len(heights) - 1
        while l < r:
            # A. Determine current area and update if larger
            width = r - l
            area = width * (min(heights[l], heights[r]))
            if area > max_area:
                max_area = area

            # B. Increase counter of lower bar
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return max_area