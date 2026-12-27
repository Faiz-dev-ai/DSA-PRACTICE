class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return None

        count = 0
        temp = head

        # Count the nodes
        while temp is not None:
            count += 1
            temp = temp.next

        half = count // 2

        # Reach the preceding node
        temp = head
        pos = 1

        while temp is not None and pos < half:
            pos += 1
            temp = temp.next

        # Delete the middle node
        if temp is not None and temp.next is not None:
            temp.next = temp.next.next

        return head