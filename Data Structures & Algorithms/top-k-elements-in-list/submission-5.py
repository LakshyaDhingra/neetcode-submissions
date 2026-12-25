class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_elements = [[] for i in range(len(nums) + 1)]
        nums_dict = {}
        for n in nums:
            nums_dict[n] = 1 + nums_dict.get(n, 0)
        for n, c in nums_dict.items():
            freq_elements[c].append(n)
        
        res = []
        for i in range(len(freq_elements) -1, 0, -1):
            for n in freq_elements[i]:
                res.append(n)
                if len(res) == k:
                    return res