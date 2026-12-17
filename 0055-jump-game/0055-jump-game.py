class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        #for the zeros we need the element "farthest" to keep a trach how far we can go 
        #it keeps a check for all previous indexs not just one
        l = len(nums)
        farthest = 0
        for i in range(l) :
            if i > farthest :
                return False
            farthest = max(farthest , i+ nums[i])
        return True 