from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        number = Counter(nums).most_common()
        keys = list(number)
        output = []

        for i in range(k, 0, -1):
            output.append(keys[-1 + i][0])
        
        return output





        