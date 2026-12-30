# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        #selecting the first node 
        select1 = None
        if head is None:
            return None
        temp = head
        count = 1
        while temp is not None:
            if count == k:
                select1 = temp
                break
            temp = temp.next
            count += 1
        #selecting the second node from last 
        select2 = None
        slow = head
        fast = head
        for i in range(k):
            fast = fast.next
        while fast is not None:
            slow = slow.next
            fast = fast.next
        select2 = slow
        ##now we need to swap the select1 and select2 values onyl no need to swap the nodes 
        temp = select1.val
        select1.val = select2.val
        select2.val = temp
        return head


