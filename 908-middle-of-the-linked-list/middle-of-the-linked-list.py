# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        # listt = []
        # temp = head
        # while temp is not None:
        #     listt.append(temp)
        #     temp = temp.next
        # #now we get the list then we need to find the list length and we can estimate the middle value
        # length = len(listt)
        # middle = length//2
        # return listt[middle]
        ##USING THE TWO POINTER FAST AND SLOW CONCEPT 
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow

        