class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """Find the indices [i,j] where nums[i]+nums[j]==target.
        Using a hashmap, we only traverse nums once and stop once we find the target."""
        # --- 1. Initialization ---
        num_map = {}
        for i, num in enumerate(nums):
            # --- 2. Test if difference is already in the map (only one solution required)
            diff = target - num
            if diff in num_map:
                return [num_map[diff], i]
            # --- 3. Else, add number to map ---
            else:
                num_map[num] = i