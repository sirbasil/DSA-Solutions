class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        if max(nums) < 0:
            return max(nums)
        
        curr = max_curr = 0
        
        for i in nums:
            curr += i
            max_curr = max(curr,max_curr)
            if curr < 0:
                curr = 0
        
        return max_curr        