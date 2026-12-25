class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, number in enumerate(nums):
            found = target - number
            if found not in seen:
                seen[number] = index
            else:
                return [seen[found], index]



        