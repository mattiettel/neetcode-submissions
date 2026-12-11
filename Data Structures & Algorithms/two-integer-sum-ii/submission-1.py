class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # num_map: {num : idx}
        num_map = defaultdict(int)
        for i, num in enumerate(numbers):
            # diff = numbers[j] = target - numbers[i]
            diff = target - num
            if diff in num_map:
                # Perform 1-indexing
                return [num_map[diff]+1, i+1]
            num_map[num] = i