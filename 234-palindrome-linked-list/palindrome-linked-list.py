# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        temp = head
        original = []
        while temp is not None:
            original.append(temp.val)
            temp = temp.next
        temp = head
        prev = None
        reversed = []
        while temp is not None:
            front = temp.next
            temp.next = prev
            prev = temp 
            temp = front
        temp = prev
        while temp is not None:
            reversed.append(temp.val)
            temp = temp.next
        return original == reversed
        