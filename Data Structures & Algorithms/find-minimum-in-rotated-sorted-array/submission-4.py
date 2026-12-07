class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1 
        smallest = nums[0]

        while left <= right:
            middle = (right - left) // 2  + left
            #we are doing a comparison of values
            print(left, right, nums[middle])
            if nums[middle] > nums[right]:
                left = middle + 1
            else:
                smallest = min(smallest, nums[middle])
                right = middle - 1
            
            
        
        return smallest



        