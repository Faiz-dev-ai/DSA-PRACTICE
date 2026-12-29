# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next

class Solution:
    def insertAtTail(self, head, X):
        """
        :type head: Optional[ListNode]
        :type x: int
        :rtype: Optional[ListNode]
        """
        newnode = ListNode(X)
        if head is None:
            head = newnode
            return head
        temp = head
        prev = None
        while temp is not None:
            prev = temp
            temp = temp.next
        prev.next = newnode
        newnode.next = temp
        return head