# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #we can use a fixed difference of n between the two pointers in the list
        slow = head
        fast = head
        prev = None
        #first we can move our fast pointer to the n spot
        for i in range(n):
            if fast.next:
                fast = fast.next
            else:
                #basically if we reached the end, then we need to return empty
                return head.next
        
        while fast:
            fast = fast.next
            prev = slow
            slow = slow.next
            print("skibidi")
        
        print(slow.val, head.val)
        

    
        prev.next = slow.next
        return head

        