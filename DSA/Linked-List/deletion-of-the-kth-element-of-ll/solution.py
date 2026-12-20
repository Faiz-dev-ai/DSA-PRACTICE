# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next
class Solution:
    def deleteKthNode(self, head, k):
        answer = []

        if head is None:
            return None

        temp = head

        # Convert linked list into normal list
        while temp is not None:
            answer.append(temp.data)
            temp = temp.next

        # Delete the Kth element
        if 1 <= k <= len(answer):
            answer.pop(k - 1)
        else:
            return head

        if len(answer) == 0:
            return None

        # Convert normal list back into linked list
        head = ListNode(answer[0])
        temp = head

        for i in range(1, len(answer)):
            temp.next = ListNode(answer[i])
            temp = temp.next

        return head



        