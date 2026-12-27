class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        answer = []
        temp = head

        while temp is not None:
            answer.append(temp.val)
            temp = temp.next

        n = len(answer)
        half = n // 2

        if n == 0:
            return None

        answer.pop(half)

        if len(answer) == 0:
            return None

        head = ListNode(answer[0])
        temp = head

        for i in range(1, len(answer)):
            temp.next = ListNode(answer[i])
            temp = temp.next

        return head