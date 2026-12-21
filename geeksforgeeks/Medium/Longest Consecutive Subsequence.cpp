class Solution:
    def longestConsecutive(self, arr):
        # code here
        arr = set(arr)
        count = 0
        for i in arr:
            if i-1 not in arr:
                curr = 1
                x = i
                while (x + 1) in arr:
                    x +=1
                    curr += 1
                count = max(count,curr)
            
        return count
                