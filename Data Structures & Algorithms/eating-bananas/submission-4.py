class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        import numpy as np

        # --- 1. Sort piles to apply binary search ---
        piles.sort()

        # --- 2. Determine k-range ---
        # Min: Finish the smallest pile in one sitting
        k_min = 1
        # Max: Use h/len(piles) hours for all piles
        k_max = int(np.ceil((piles[-1]) / (h // len(piles))))

        # --- 3. Use binary search to find minimum k ---
        l, r = k_min, k_max
        print(f"------------------------")
        print(f"{k_min=}, {k_max=}")
        print(f"------------------------")
        
        min_k=k_max

        while l <= r:
            k = l + (r-l) // 2
            print(f"Attempting {k=} ({l=}, {r=})")
            hours_to_eat = int(sum(np.ceil(np.divide(piles, k))))
            # Update min_k
            if hours_to_eat <= h:
                min_k=min(min_k, k)
                r = k-1
            # Exceeding time limit - k must be faster
            else:
                l = k+1

        return min_k

