class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        op = [1]
        l = len(nums)
        pref = 1
        for i in range(1,l) :
            pref = pref*nums[i-1]
            op.append(pref)
        post = 1
        for i in range(l-2,-1,-1) :
            post *= nums[i+1]
            op[i] *= post
        return op