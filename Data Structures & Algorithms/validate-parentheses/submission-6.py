class Solution:
    def isValid(self, s: str) -> bool:
        #the most recently opened thing must be closed first
        #so LIFO is required here, so a stack data structure is appropriate

        outstanding_open = []

        #if it is any of the starting bracket, every close bracket has a corresponding open bracket of the same type
        #if i meet any closer and the top stack is either empty or not correct, we just return false alr
        
        mappings = {
            ")":"(",
            "}" : "{",
            "]" : "["
        }

        for char in s:
            if char in "({[":
                outstanding_open.append(char)
            elif char in ")}]":
                if len(outstanding_open) > 0 and outstanding_open[-1] == mappings[char]:
                    outstanding_open.pop()
                else:
                    return False
        
        return len(outstanding_open) == 0