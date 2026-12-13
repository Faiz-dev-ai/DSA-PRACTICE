# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        temp = head
        prev = None

        while temp is not None and temp.next is not None:
            second = temp.next
            front = second.next

            # Swap the current pair
            temp.next = front
            second.next = temp

            # Connect with the previous pair
            if prev is not None:
                prev.next = second
            else:
                head = second

            # Move to the next pair
            prev = temp
            temp = front

        return head