class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:

        n = len(nums)
        s = []
        res = [-1] * n

        for i in range(2 * n):

            while s and nums[i % n] > nums[s[-1]]:
                popped = s.pop()
                res[popped] = nums[i % n]

            if i < n:
                s.append(i)

        return res