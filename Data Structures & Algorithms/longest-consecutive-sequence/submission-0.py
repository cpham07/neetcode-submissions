class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashed = set(nums)
        best = 0

        for num in hashed:
            if (num - 1) not in hashed:
                curr = num
                length = 1
                while (curr + 1) in hashed:
                    length += 1
                    curr += 1
                best = max(best, length)
        return best

        