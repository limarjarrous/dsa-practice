# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        '''
        # 2-pass solution
        # count nodes
        curr = head
        nodes = 0
        while curr:
            nodes += 1
            curr = curr.next
        
        # skip the n-th node
        curr = head
        prev = None
        new_head = None
        n = nodes - n

        if n == 0:
            return curr.next
        
        while curr and n > -1:
            if n == 0:
                prev.next = curr.next
                curr = curr.next
                return head
            else:
                prev = curr
                curr = curr.next
            n -= 1
        
        return head
        '''
        # i guess this is a 1-pass solution, 
        # since fast loops through the LL once, 
        # while we keep the slow pointer where we want it to be
        slow = fast = head
        
        # create a gap of n nodes between slow and fast
        for _ in range(n):
            fast = fast.next

        # if the requested node was the first one
        if not fast:
            return head.next

        # move the gap to the end of the LL
        while fast.next:
            slow = slow.next
            fast = fast.next

        # skip the requested node
        slow.next = slow.next.next

        return head