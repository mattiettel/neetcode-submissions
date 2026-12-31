class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """Replace `k` chars in `s` to get the longest window.""" 
        # --- 0. Initialization ---
        max_substr = 0
        l = 0
        count_map = defaultdict(int)

        # --- 1. Main Loop: Find maximum window size ---
        for r in range(len(s)):
            count_map[s[r]] += 1
            # A. Compress window left if invalid
            while (r - l + 1) - max(count_map.values()) > k:
                # Reduce counter of deleted element
                count_map[s[l]] -= 1
                l += 1
            # B. Update result
            max_substr = max(max_substr, (r - l + 1))

        return max_substr