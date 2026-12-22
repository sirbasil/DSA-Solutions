class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        current_sum = 0
        n = len(nums)
        minimal = n + 1
        
        for r in range(n):
            current_sum += nums[r]
            while current_sum >= target:
                minimal = min(minimal,r - l + 1)
                current_sum -= nums[l]
                l += 1
            
                
            
        return minimal if minimal < n + 1 else 0
        