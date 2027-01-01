class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashed = set(nums)
        best = 0

        for i in hashed:
            if i - 1 not in hashed:
                len = 1
                curr = i
                while curr + 1 in hashed:
                    len += 1
                    curr += 1
                best = max(best, len)
        return best
            
                


        