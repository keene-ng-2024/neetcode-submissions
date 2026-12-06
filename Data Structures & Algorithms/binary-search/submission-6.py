class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #the binary search algorithm is mostly just halving and halving
        left = 0
        right = len(nums) -1
        
        #always check middle first right?

        
        
        while(left <= right):
            middle = ((right - left) // 2) + left
            if target == nums[middle]:
                return middle
            elif target < nums[middle]:
                right = middle - 1
            else:
                left = middle + 1
        
        return -1
        


