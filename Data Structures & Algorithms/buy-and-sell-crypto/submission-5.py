class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """Time O(n), Memory O(1) by using a minimum pointer L.""" 
        max_pl, l = 0, 0
        # --- Main Loop: Update L to find Low and PL to find max profit ---
        for i in range(len(prices)):
            # A. Update L to find lowest entry
            if prices[i] < prices[l]:
                l = i

            # B. Update PL
            max_pl = max(max_pl, prices[i]-prices[l])

        return max_pl