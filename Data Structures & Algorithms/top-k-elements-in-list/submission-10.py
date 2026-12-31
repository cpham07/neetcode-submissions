from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        buckets = [[] for i in range(len(nums) + 1)]

        for key, value in Counter(nums).items():
            buckets[value].append(key)
        
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                result.append(num)
            if (len(result) == k):
                return result
        return result


        
        


        