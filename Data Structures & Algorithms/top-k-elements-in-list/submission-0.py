class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counter = dict()

        for i in range(len(nums)):
            if nums[i] not in counter:
                counter[nums[i]] = 1
                continue
            counter[nums[i]] += 1

        buckets = [[] for _ in range(len(nums)+1)]

        for key in counter.keys():
            buckets[counter[key]].append(key)

        top_k = []

        for i in range(len(nums), -1, -1):
            for j in range(len(buckets[i])):
                top_k.append(buckets[i][j])
                if len(top_k) == k:
                    break
            if len(top_k) == k:
                break

        return top_k
