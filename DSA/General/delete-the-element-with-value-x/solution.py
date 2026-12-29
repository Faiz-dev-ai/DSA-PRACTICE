# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next

class Solution:
    def deleteNodeWithValueX(self, head, X):
        """
        :type head: Optional[ListNode]
        :type x: int
        :rtype: Optional[ListNode]
        """
        new_node = ListNode(X)
        if head is None:
            return None
        temp = head
        prev = None
        #deleting head case
        if new_node.data == head.data:
            return head.next
        while temp is not None:
            if temp.data == new_node.data:
                prev.next = temp.next
                return head
            prev = temp
            temp = temp.next
        return head

