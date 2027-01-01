# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #reverse order
        #the new linked list is minimally the length of the longest of the two lists
        #O(1) space that means adding just based on stuff in the list

        #then we just go thru and add them to a total value lowk

        multiplier = 1
        total = 0

        while l1:
            total += multiplier * l1.val
            multiplier = multiplier *10
            l1 = l1.next

        multiplier = 1
        while l2:
            total += multiplier * l2.val
            multiplier = multiplier *10
            l2 = l2.next
        
        total = str(total)
        dummy = ListNode()
        pointer = dummy

        for num in total[::-1]:
            pointer.next = ListNode(int(num))
            pointer = pointer.next
        
        return dummy.next
        

        

