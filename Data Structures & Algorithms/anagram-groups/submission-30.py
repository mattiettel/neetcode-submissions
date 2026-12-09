class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # Use defaultdict to prevent error if strs == []
        ana_map = defaultdict(list)

        # O(n): only go over strs once, adding them to a hashmap
        for s in strs:
            key = ''.join(sorted(s))    # Identify anagram of s as key
            ana_map[key].append(s)      # Add anagram to collection of keys

        # Return only the values of the hashmap
        return list(ana_map.values())
