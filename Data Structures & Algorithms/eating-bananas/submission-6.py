import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #integer array where piles[i]
        #minimum integer k so that u can eat all bananas within h hours
        #each hour u choose a pile of banana and eat k banana from that pile

        #within h hours. actually the maximum rate u go is the largest number in the pile
        #you calculate the total hours, if it is larger then u go towards the maximum number
        #if it is smaller then u go towards the smallest number
        limit = max(piles)
        base = 1
        lowest = limit

        #we gon calculate the time it takes each time 
        while base <= limit:
            middle = (limit - base) // 2 + base
            time_taken = 0
            for pile in piles:
                time_taken += math.ceil(pile/middle)

            print(time_taken,middle, base, limit)

            if time_taken <= h:
                limit = middle -1
                lowest = min(lowest,middle)
            else:
                base = middle + 1
        
        return lowest


