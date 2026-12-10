# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        l = []
        temp = head
        m = 0
        while temp:
            l.append(temp.val)
            temp = temp.next
        k = l[::-1]
        
        for i in range(len(l)//2):
            m = max(m,l[i] + k[i])


        return m
        


        