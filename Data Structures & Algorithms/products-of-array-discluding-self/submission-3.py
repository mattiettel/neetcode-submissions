class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # --- 0. Initialization ---
        prod, n_zeros, idx_zero = 1, 0, 0

        # --- Pass 1: Determine product, handle zeros ---
        for i, num in enumerate(nums):
            if num == 0:
                # Determine zero and its index
                n_zeros +=1
                idx_zero = i
                # Return only zeros if more than one zero occurs
                if n_zeros > 1:
                    return [0] * len(nums)
                else:
                    nums[i] = 1
            else:
                prod *= num
        
        # Pass 2: Determine output via division
        if n_zeros == 1:
            output = [0] * len(nums)
            output[idx_zero] = prod
        else:
            output = [prod // num for num in nums]
        return output