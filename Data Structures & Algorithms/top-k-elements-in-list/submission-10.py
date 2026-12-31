class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        res = []
        for i in range(k):
            values = c.items()
            m = max(values, key=lambda x: x[1]) 
            res.append(m[0])
            del c[m[0]]                         
        return res