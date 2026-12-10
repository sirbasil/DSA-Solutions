# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        l = []
        temp = head
        maxx = m = 0
        while temp:
            l.append(temp.val)
            temp = temp.next
        k = l[::-1]
        
        for i in range(len(l)//2):
            maxx = l[i] + k[i]

            m = max(maxx,m)


        return m
        


        