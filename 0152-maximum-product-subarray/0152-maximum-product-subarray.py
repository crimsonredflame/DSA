class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        currmax = nums[0]
        currmin = nums[0]
        res = nums[0]
        for i in range(1,len(nums)) :
            temp = max(nums[i],currmin*nums[i], currmax*nums[i])
            currmin = min(nums[i],currmax*nums[i], currmin*nums[i])
            currmax = temp
            res = max(currmax,res)
        return res