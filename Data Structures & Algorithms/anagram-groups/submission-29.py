class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        ana_map = defaultdict(list)

        for s in strs:
            key = ''.join(sorted(s))
            ana_map[key].append(s)

        return list(ana_map.values())
