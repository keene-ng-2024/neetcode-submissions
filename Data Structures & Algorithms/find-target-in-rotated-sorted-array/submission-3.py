class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            middle = (right - left) // 2 + left
            if nums[middle] == target:
                return middle

            if nums[middle] < nums[right]:
                #it is on the right side
                #for the right side, if your number is larger than right 
                if target > nums[right] or target < nums[middle]:
                    right = middle - 1
                else:
                    left = middle + 1
            else:
                #it is on the left side
                #for the left side, if your number is smaller than the left
                if target < nums[left] or target > nums[middle]:
                    left = middle + 1
                else:
                    right = middle - 1
                #if your number is equal to or larger than the left

        
        return -1
