from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        d = defaultdict(list)

        for s in strs:
            d[tuple(sorted(Counter(s).items()))].append(s)
        
        return list(d.values())

        