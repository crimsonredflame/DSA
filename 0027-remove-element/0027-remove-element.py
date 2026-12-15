class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        l = len(nums)
        ptr = 0
        for i in range(l) :
            nums[ptr] = nums[i] 
            if nums[i] != val :
                ptr += 1
            
        return ptr
            
            