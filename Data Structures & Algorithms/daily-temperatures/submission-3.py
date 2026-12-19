class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """Use hashmap for O(1) lookup and stack to track indices (O(n))."""
        from collections import deque

        # --- 1. Initialization ---
        # temp for O(1) temperature look-up
        temp = defaultdict(int)
        # idx_stack to link indices and keep count
        idx_stack = deque()

        temp[0] = temperatures[0]
        idx_stack.append(0)

        result = [0] * len(temperatures)

        # --- 2. Main Loop: Add to dict and pop until higher
        for i in range(1, len(temperatures)):
            # A. Add element to hashmap
            temp[i] = temperatures[i]
            # B. Pop indices as long as elements are remaining AND temperature is hotter 
            while idx_stack and temp[i] > temp[idx_stack[-1]]:
                prev_idx = idx_stack.pop()
                result[prev_idx] = i - prev_idx

            # Finally, append index
            idx_stack.append(i)
                

        return result
