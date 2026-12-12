# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        temp = head
        before = None
        pos = 1

        # Step 1: Reach the left position
        while pos < left:
            before = temp
            temp = temp.next
            pos += 1

        # Save the starting node of the section
        start = temp
        prev = None

        # Step 2: Reverse the required section
        while pos <= right:
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front
            pos += 1

        # Step 3: Reconnect the section
        if before is not None:
            before.next = prev
        else:
            head = prev

        start.next = temp

        return head