from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        #so the intuiton is we want to build a deque that is always in descending order
        #so if the thing that comes in is smaller its fine to build
        #but if the thing that comes in is larger, it clears everything else before it

        #to add to the right is .append()
        #to add to the left is .appendleft()
        #to remove from the right is .pop()
        #to remove from the left is .popleft()
        #peek left is dq[0]
        #peek right is dq[-1]

        dq = deque()

        #i think when da window shrink, just look at the left and see if it is the same
        #if not then just wtv, if it is then we need to popleft

        answer = []
        left = 0

        for i in range(len(nums)):
            if len(dq) == 0:
                dq.append(nums[i])
            else:
                while len(dq) > 0 and nums[i] > dq[-1]:
                    dq.pop()
                
                dq.append(nums[i])
            #print(dq)
            if i - left == (k-1):
                answer.append(dq[0])
                if nums[left] == dq[0]:
                    dq.popleft()
                left += 1

        
        return answer




