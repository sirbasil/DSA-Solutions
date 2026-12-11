class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        s = []
        h = {}
        for i in nums2:
            while s and i > s[-1]:
                popped = s.pop()
                h[popped] = i
            s.append(i)
        while s:
            h[s.pop()] = -1

        return [h[num] for num in nums1]
        