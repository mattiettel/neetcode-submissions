class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while (r-l) > 1:
            i = l + (r - l) // 2

            if nums[i] > nums[r]:
                l = i
            else:
                r = i

        return nums[r] if nums[r] < nums[l] else nums[l]