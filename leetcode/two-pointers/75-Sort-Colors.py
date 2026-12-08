class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        m = max(nums)
        freq = [0] * (m +1)
        for i in nums:
            freq[i] += 1
        j = 0
        for i in range(len(freq)):
            while freq[i] > 0:
                nums[j] = i
                j += 1
                freq[i] -= 1