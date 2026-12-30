# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        visited = set()
        if headA is None:
            return None
        if headB is None:
            return None
        temp1 = headA
        temp2 = headB
        while temp1 is not None:
            visited.add(temp1)
            temp1 = temp1.next
        while temp2 is not None:
            if temp2 in visited:
                return temp2
            temp2 = temp2.next

        