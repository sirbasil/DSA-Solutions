# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head):
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next and prev.next.next:
            curr = prev.next
            temp = curr.next

            curr.next = temp.next
            temp.next = curr
            prev.next = temp

            prev = curr

        return dummy.next
