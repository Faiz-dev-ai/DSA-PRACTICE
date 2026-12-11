# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:

        # Remove duplicate groups at the head
        while head is not None and head.next is not None and head.val == head.next.val:
            temp = head

            while temp is not None and temp.val == head.val:
                temp = temp.next

            head = temp

        # Check whether the entire list was removed
        if head is None:
            return None

        prev = head
        temp = head.next

        # Middle and tail deletion
        while temp is not None:

            if temp.next is not None and temp.val == temp.next.val:
                duplicate = temp.val

                while temp is not None and temp.val == duplicate:
                    temp = temp.next

                prev.next = temp

            else:
                prev = temp
                temp = temp.next

        return head