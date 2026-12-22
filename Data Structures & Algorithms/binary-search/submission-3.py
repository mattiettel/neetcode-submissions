class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1

        # Main loop: Test center of [l,r] each time.
        while l < r:
            i = (l+r) // 2
            # A. Target found
            if nums[i] == target:
                return i
            # B. Smaller -> increase left end
            elif nums[i] < target:
                l = i+1
            # C. Larger -> reduce right end
            else:
                r = i

        # l==r - index not contained.
        return l if nums[l] == target else -1