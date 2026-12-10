# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy = ListNode(0,head)
        curr = before =  dummy
        prev = nxt = None
        c = 1
        while c != left:
            curr = curr.next
            c += 1
        before = curr
        left_node = curr.next
        curr = left_node
        prev = None
        while c != right+1:
            c += 1
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        after = curr
        before.next = prev
        left_node.next = after
        return dummy.next