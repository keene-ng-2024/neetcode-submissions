"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        #iterate through once, creating listnode objects are tied to a hashmap
        #the object itself being the key

        db = {}

        iterator = head

        while iterator:
            temp = Node(iterator.val,iterator.next, iterator.random)
            db[iterator] = temp

            iterator = iterator.next
        
        for key in db:
            #we need to edit the values of each so they point at the newly created objects
            temp = db[key]
            if temp.next:
                temp.next = db[temp.next]
            if temp.random:
                temp.random = db[temp.random]
            
        if head in db:
            return db[head]
        
        return None


        