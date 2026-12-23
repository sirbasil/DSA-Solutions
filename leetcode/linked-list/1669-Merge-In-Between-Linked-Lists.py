# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        a_curr = list1
        b_curr = list1
        slow = list2
        
        for _ in range(a-1):
            a_curr = a_curr.next
        
        
        for _ in range(b+1):
            b_curr = b_curr.next
        
        while slow.next:
            slow = slow.next
        
        a_curr.next = list2

        slow.next = b_curr

        return list1