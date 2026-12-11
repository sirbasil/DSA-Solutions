# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        
        if head is None:
            return head
        
        length = 1
        temp = head

        while temp.next:
            temp = temp.next
            length += 1
        k = k % length
        if k == 0:
            return head
        
        
        temp.next = head

        
        
        curr = head
        prev = None
        n = (length - k) + 1
        for _ in range(n-1):
            prev = curr
            curr = curr.next
        
        prev.next = None
        head = curr

        return curr
        

            
        
        