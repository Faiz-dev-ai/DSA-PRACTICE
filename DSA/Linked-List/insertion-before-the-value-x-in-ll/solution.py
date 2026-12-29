# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next

class Solution:
    def insertBeforeX(self, head, X, val):
        """
        :type head: Optional[ListNode]
        :type x: int
        :type val: int
        :rtype: Optional[ListNode]
        """
        newnode = ListNode(val)
        if head is None:
            head = newnode
            return head
       

        temp = head
        prev = None
        if head.data == X:
            head = newnode
            head.next = temp
            return head
        while temp is not None:
            if temp.data == X:
                prev.next = newnode
                newnode.next = temp
                return head
            prev = temp
            temp = temp.next

        return head

