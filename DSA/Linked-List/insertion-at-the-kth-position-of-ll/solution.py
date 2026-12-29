class Solution:
    def insertAtKthPosition(self, head, X, k):
        if k < 1:
            return head

        new_node = ListNode(X)

        if k == 1:
            new_node.next = head
            return new_node

        temp = head
        prev = None
        count = 1

        while temp is not None:
            if count == k:
                prev.next = new_node
                new_node.next = temp
                return head

            prev = temp
            temp = temp.next
            count += 1

        # Handle insertion at the end
        if count == k and prev is not None:
            prev.next = new_node

        return head