# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #they should be reordered 
        #0, n-1, 1, n-2, 2, n-3
        #0, n-(n-2), n-(n-3), 
        #some arithmetic actaully is splittin git in half, the first half is represented in ascending order (as is)
        #the other half is in the reverse order, but can i tell the length of a linked list ? also no right
        
        #o(n) time and o(1) space, meaning the algorithm is purely on reordering, no duplicating this list


        #so my thinking is basically one pass, find the mid point, then reverse the linked list from that point
        #the middle is the floor of the thing
        dummy = head
        dummy2 = head
        counter = 0
        while dummy:
            dummy = dummy.next
            counter += 1

        middy = counter // 2

        second_counter = 1

        while second_counter <= middy:
            
            second_counter += 1
            dummy2 = dummy2.next

        
        prev = None
        #print(dummy2.val)


        while dummy2:
            temp = dummy2.next
            dummy2.next = prev
            prev = dummy2
            dummy2 = temp
        
        #print(prev.val)
        

        counter = 0
        pointing = head
        while prev:
            if counter % 2 == 0:
                if head:
                    head = head.next
                    if pointing != prev: 
                        print(pointing.val, prev.val)
                        pointing.next = prev
                print(prev.val)
                prev = prev.next
                #print(pointing.val)
                print("skib")
                
            else:
                #temp = prev.next
                pointing.next = head
                #if head:
                    #head = head.next
                #prev = temp
                #print("RAM")
            
            if pointing:
                pointing = pointing.next
            counter += 1
            print("round " + str(counter))
            #print(prev.val)

        
        return None

            



        
        
        