class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if head is None:
            return None

        slow = head
        fast = head
        prev = None

        # Establish a gap of n steps
        for i in range(n):
            fast = fast.next

        # Maintain the gap
        while fast is not None:
            prev = slow
            slow = slow.next
            fast = fast.next

        # Handle head deletion
        if prev is None:
            return head.next

        # Delete the required node
        prev.next = slow.next

        return head

    