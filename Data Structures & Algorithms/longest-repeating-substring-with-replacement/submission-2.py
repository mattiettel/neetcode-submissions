class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """Time O(n), Memory O(1).
        Replace `k` chars in `s` to get the longest window.
        Using frequency counter to only look up `count_map` if values change.
        """ 
        # --- 0. Initialization ---
        max_substr, max_freq = 0, 0
        l = 0
        count_map = defaultdict(int)

        # --- 1. Main Loop: Find maximum window size ---
        for r in range(len(s)):
            count_map[s[r]] += 1
            # A. Frequency counter for O(1) lookup
            max_freq = max(max_freq, count_map[s[r]])
            # B. Compress window left if invalid
            while (r - l + 1) - max_freq > k:
                # Reduce counter of deleted element
                count_map[s[l]] -= 1
                l += 1
            # C. Update result
            max_substr = max(max_substr, (r - l + 1))

        return max_substr