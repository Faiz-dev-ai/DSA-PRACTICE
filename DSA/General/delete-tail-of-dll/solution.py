"""
# Definition for a Node.
class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next
"""

class Solution:
    def deleteTail(self, head: ListNode) -> ListNode:
        # Your code goes here
        if head is None:
            return None
        temp = head
        back = None
        #single element
        if head.next == None:
            head = None
            return head
        while temp.next is not None:
            back = temp
            temp = temp.next
        temp.prev.next = None
        
        return head
