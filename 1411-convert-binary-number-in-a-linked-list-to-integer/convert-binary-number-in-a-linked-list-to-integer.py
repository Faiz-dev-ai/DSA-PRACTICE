# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        number = 0
        temp = head

        while temp is not None:
            number = number * 2 + temp.val
            temp = temp.next

        return number


            
