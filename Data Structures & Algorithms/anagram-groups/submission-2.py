class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)

        for s in strs:
            count = [0] * 26 # this is what we need to learn from

            for c in s:
                count[ord(c) - ord("a")] += 1
            
            d[tuple(count)].append(s)
        
        return list(d.values())

        