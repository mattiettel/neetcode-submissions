class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """Find length of longest substring with sliding window via set."""
        # --- 0. Edge Cases <= 1 elements collide with counters ---
        if not s:
            return 0

        if len(s) == 1:
            return 1

        # --- 1. Initialization ---
        r = 1
        max_num = 1
        s_set = set(s[0])

        # --- 2. Main Loop: Find longest sequence ---
        while r < len(s):
            # A. Duplicate case
            if s[r] in s_set:
                # Pop duplicate
                s_set.remove(s[r-len(s_set)])
            # B. Add new element
            else:
                s_set.add(s[r])
                r += 1
            # C. Update max len
            max_num = max(max_num, len(s_set))

        return max_num
