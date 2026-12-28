# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        visited = set()
        if head is None:
            return None 
        temp = head
        while temp is not None:
            visited.add(temp)
            if temp.next in visited:
                return temp.next
            temp = temp.next
        return None

