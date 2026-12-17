class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = defaultdict(int)

        if not nums:
            return 0

        for num in nums:
            # Add unique
            if not seq[num]:
                # Connect adjacent sequences
                seq[num] = seq[num-1] + seq[num+1] + 1
                # Update existing sequence ends
                seq[num-seq[num-1]] = seq[num]
                seq[num+seq[num+1]] = seq[num]

        return max(seq.values())