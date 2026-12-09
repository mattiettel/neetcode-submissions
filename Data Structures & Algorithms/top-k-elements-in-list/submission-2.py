class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # --- 1. Initialization ---
        # Use hashmap {num: count} to track al nums via O(n)
        counter = defaultdict(int)

        # --- 2. Aggregate nums ---
        for num in nums:
            counter[num] += 1

        # --- 3. Sort descendingly by occurence ---
        sorted_counter = dict(sorted(counter.items(), key=lambda x: x[1], reverse=True))

        # --- 4. Extract sorted keys, return top k ---
        keys = list(sorted_counter.keys())
        return keys[:k]