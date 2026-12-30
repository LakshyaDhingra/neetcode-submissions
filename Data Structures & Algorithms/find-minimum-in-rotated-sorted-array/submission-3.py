class Solution:
    def findMin(self, nums: List[int]) -> int:
        # O(n^2) complexity
        for i in range(0, len(nums)):
            if nums[0] > nums[-1]:
                x = nums.pop()
                nums.insert(0,x)
            else:
                return nums[0]