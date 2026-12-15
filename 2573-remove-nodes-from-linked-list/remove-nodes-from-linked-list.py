# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        prev = None
        temp = head
        while temp is not None:
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front
        head = prev
        maximum = head.val
        prev = head
        while prev is not None and prev.next is not None:
            temp = prev.next
            if temp.val < maximum:
                prev.next = temp.next
            else:
                maximum = temp.val
                prev = prev.next
        prev = None
        temp = head
        while temp is not None:
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front
        return prev

