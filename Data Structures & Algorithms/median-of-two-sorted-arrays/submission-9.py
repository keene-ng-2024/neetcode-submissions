class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #we need to find which one is the smaller array first.

        if len(nums1) >= len(nums2):
            smaller_array = nums2
            larger_array = nums1
        else:
            smaller_array = nums1
            larger_array = nums2
        
        #okay then we work binary search with the smaller one, because they will not exceed the half
        left = 0
        right = max(len(smaller_array),0)
        median_pos = (len(nums1) + len(nums2)) // 2


        #if either are empty, then we just need to do the median check on itself


        #we also want to keep track of the array lengths, so that we can decide if we need to assign their right and left pointers with some 
        #form of infinity so that 

        while left <= right:
            middle = (right - left) // 2 + left
            remaining = median_pos - middle

            #now the cases, for the neighbours of these places
            #i need to check to the left of this cut, because if it is the first item,
            #it cant deduct any further
            #i also need to check to the right of this cut, because if it is the last item
            #i cant push forward any 
            #this is the left and right of the partition

            print(middle)
            smaller_left = smaller_array[middle - 1] if middle > 0 else float('-inf')
            smaller_right = smaller_array[middle] if middle < len(smaller_array) else float('inf')
            larger_left = larger_array[remaining - 1] if remaining > 0 else float('-inf')
            larger_right = larger_array[remaining] if remaining < len(larger_array) else float('inf')

            if smaller_left > larger_right:
                #we need to shrink
                right = middle - 1
                print("proc first conditon")
            elif larger_left > smaller_right:
                #we need to cover even more
                left = middle + 1
                print("proc second condition")
            else:
                #if its here right means that it is already satisfactory!!
                #if (len(nums1) + len(nums2)) % 2 == 0:
                    #median = (max(smaller_left, larger_left) + min(smaller_right, larger_right)) / 2
                #else:
                    #median = (min(smaller_right, larger_right))
                
                #return median
                break
            
        if (len(nums1) + len(nums2)) % 2 == 0:
            print(smaller_left, larger_left, smaller_right, larger_right)
            median = (max(smaller_left, larger_left) + min(smaller_right, larger_right)) / 2
        else:
            median = (min(smaller_right, larger_right))
            
        return median
            
        
        #return 0