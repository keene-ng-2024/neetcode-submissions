class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #its a window, and we build it by looking at the next element, so for loop suffices
        #but then if I hit a condition that stops me from basically clearing it, I got to move my left
        #move my left pointer by some amount, so how do i decide how much to move my left pointer by?
        #check if my window size is larger than the len? it should never be more than the len right
        #so if it is i should just move regardless, because if that specific time it doesnt even work anymore
        #it can never be valid anyway. the idea is on the remainder, so we only deduct from remainder
        #when the count is more than 0, we add back to remainder, when the count is more than zero after removal
        #which is an addition to the count after what was removed, so we should just move it like that 

        window_size = len(s1)
        db = {}
        remainder = window_size

        #we build the db first for counts of each character
        for char in s1:
            if char not in db:
                db[char] = 0
            db[char] += 1
    
        #lets iterate through the s2, right pointer being the loop itself, we initialise a left pointer
        left = 0
        for i in range(len(s2)):
            #so we only move left, when the new i - left = window size
            #this ensures that at anytime our window is the correct size before further processing
            if (i - left) == window_size:
                if s2[left] in db:
                    db[s2[left]] += 1
                    if db[s2[left]] > 0:
                        remainder += 1
                left += 1
            
            if s2[i] in db:
                db[s2[i]] -= 1
                if db[s2[i]] >= 0:
                    remainder -= 1
            
            if remainder == 0:
                return True
        

        return False
            



        