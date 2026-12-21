class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        # --- Inner functions ---
        def boundary_idx(i: int, h_max: int, dir: int) -> int:
                """Finds the boundary of a box in left (`dir`=-1) or right (`dir`=+1) direction."""
                nonlocal checked
                # Accept only forward or backward directions
                if dir not in [-1, 1]:
                    raise ValueError(f"Invalid direction `{dir=}`. Use [-1, 1].")

                # Move to the final box-bounding position
                # Go to index ends as edges have already been checked
                j = i
                while j >= 0 and j < len(heights):
                    checked[j][h_max] = True

                    # End condition: left/right end reached
                    if (j == 0 and dir == -1) or (j == len(heights)-1 and dir == 1):
                        return j
                    if heights[j+dir] >= h_max:
                        j += dir
                    else:
                        break
                return j

        # Handle edge case to simplify following
        if len(heights) == 1:
            return heights[0]

        # Use bool map to check boxes only once
        # NO COPY ([ [False] * max(heights) ] * len(heights)), but independet arrays
        max_area = max(heights)
        checked = [ [False for _ in range(max_area+1)] for _ in range(len(heights))]

        for i, h in enumerate(heights):
            # --- 1. Find tallest neighbor ---
            # Skip if neighbor has already been checked
            l, r = 0, 0
            height = 0
            # A. Left side
            if i == 0 and i < len(heights)-1:
                l = 0
                r = min(h, heights[i+1])
                height = r
                if checked[i+1][height]:
                    continue
            # B. Right side
            if i > 0 and i == len(heights)-1:
                r = 0
                l = min(h, heights[i-1])
                height = l
                if checked[i-1][height]:
                    continue
            # C. In between
            if i > 0 and i < len(heights)-1:
                l, r = min(heights[i-1], h), min(heights[i+1], h)
                height = max(l, r)
            
                # D. Skip if combination was already checked
                if checked[i-1][height] or checked[i+1][height]:
                    continue

            # --- 2. Check area in direction of tallest neighbor ---
            # Auto-determine bounding indices in left, right direction
            j = boundary_idx(i=i, h_max = height, dir = -1)
            k = boundary_idx(i=i, h_max = height, dir = 1)
            
            width = abs(j-k) + 1
            if width * height > max_area:
                max_area = width * height

        return max_area


            

