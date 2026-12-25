class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l , r ,jumps = 0,0,0
        farthest = 0
    
        while l<=r and r < len(nums)-1:
            for i in range(l,r+1) :
                farthest = max(farthest,nums[i] + i)
            l = r+1
            r = farthest
            jumps+= 1
        return jumps