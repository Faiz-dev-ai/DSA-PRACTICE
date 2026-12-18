# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next

class Solution:
    def deleteTail(self, head):
        if head is None or head.next is None:
            return None

        temp = head

        while temp is not None:
            if temp.next.next is None:
                temp.next = None
                break

            temp = temp.next

        return head