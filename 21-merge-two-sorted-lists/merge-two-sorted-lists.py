# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # answer1 = []
        # answer2 =[]
        # temp1 = list1
        # temp2 = list2
        # while temp1 is not None:
        #     answer1.append(temp1.val)
        #     temp1 = temp1.next
        # while temp2 is not None:
        #     answer2.append(temp2.val)
        #     temp2 = temp2.next
        # #you get answer1 and answer2 as the normal lists
        # answer = answer1+answer2
        # answer.sort()
        # if len(answer) == 0:
        #     return None
        # #changing back to the linked lists
        # head = ListNode(answer[0])
        # temp = head
        # for i in range(1,len(answer)):
        #     temp.next = ListNode(answer[i])
        #     temp = temp.next
        # return head
#OPTIMIZED ALGORITHM 
        
        # Handle empty lists
        if list1 is None:
            return list2

        if list2 is None:
            return list1

        temp1 = list1
        temp2 = list2

        # Step 1: Initialize the head
        if temp1.val > temp2.val:
            head = temp2
            temp2 = temp2.next
        else:
            head = temp1
            temp1 = temp1.next

        temp = head

        # Step 2: Compare and connect
        while temp1 is not None and temp2 is not None:

            if temp1.val > temp2.val:
                temp.next = temp2
                temp2 = temp2.next
            else:
                temp.next = temp1
                temp1 = temp1.next

            temp = temp.next

        # Step 3: Connect remaining nodes
        if temp1 is not None:
            temp.next = temp1
        else:
            temp.next = temp2

        return head

            


