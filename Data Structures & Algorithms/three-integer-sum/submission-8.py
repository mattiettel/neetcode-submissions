class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        # --- 0. Edge case: no possible solution ---
        if not nums or len(nums) < 3:
            return []
        
        # Sorting nums (O(nlogn)) does not worsen algorithm complexity O(n^2)
        nums.sort()
        three_sums = []

        # --- 1. Outer Loop: Fix nums[i] ---
        for i in range(len(nums)-2):
            # Prevent multiple case aggegation
            if i>0 and nums[i] == nums[i-1]:
                continue
            
            # --- 2. Inner Loop: Find unique combinations ---
            # Use two pointers l, r to iterate throught the sublist
            l, r = i+1, len(nums)-1
            while l < r:
                # E.g., -7-4 < -(7) -> Increase left pointer
                if (nums[i] + nums[l] < -nums[r]):
                    l+=1
                elif (nums[i] + nums[l] > -nums[r]):
                    r-=1
                else:
                    three_sums.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1
                    # Prevent multiple case aggregation
                    while nums[l] == nums[l-1] and l<r:
                        l+=1
                    while nums[r] == nums[r+1] and l<r:
                        r-=1
        
        return three_sums